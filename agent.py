from dotenv import load_dotenv

from livekit import agents, rtc
from livekit.agents import AgentServer, AgentSession, Agent, room_io
from livekit.plugins import (
    tavus,
    google,
    noise_cancellation,
)

from mcp_client import MCPServerSse
from mcp_client.agent_tools import MCPToolsIntegration
import os
from dotenv import load_dotenv
load_dotenv()

from prompts import AGENT_INSTRUCTION, SESSION_INSTRUCTION

load_dotenv(".env.local")
print("LIVEKIT_URL:", os.getenv("LIVEKIT_URL"))

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=AGENT_INSTRUCTION)

server = AgentServer()

@server.rtc_session()
async def my_agent(ctx: agents.JobContext):
    session = AgentSession(
        llm=google.realtime.RealtimeModel(
            model="gemini-2.0-flash-live-001",
            voice="Aoede",
            api_key=os.getenv("GOOGLE_API_KEY"),
        ),
    )
    
    # mcp
    mcp_server = MCPServerSse(
        params={"url":os.getenv("N8N_MCP_SERVER_URL")},
        cache_tools_list=True,
        name="SSE MCP Server",
    )

    agent = await MCPToolsIntegration.create_agent_with_tools(
        agent_class = Assistant,
        mcp_servers=[mcp_server]
    )
    
    # avatar = tavus.AvatarSession(
    #     replica_id=os.getenv("REPLICA_ID"),
    #     persona_id=os.getenv("PERSONA_ID"),
    #     api_key=os.getenv("TAVUS_API_KEY"),
    # )
    # #start avatar and wait got it to join
    # await avatar.start(session, room=ctx.room)
    
    await session.start(
        room=ctx.room,
        agent=agent,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: noise_cancellation.BVCTelephony() if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP else noise_cancellation.BVC(),
            ),
        ),
    )

    try:
        await session.generate_reply(
        instructions=SESSION_INSTRUCTION,
        )
    except Exception:
        pass
    


if __name__ == "__main__":
    agents.cli.run_app(server)