import asyncio
from google.adk.apps.app import App, ResumabilityConfig
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.memory import InMemoryMemoryService
from google.genai import types

from .config import initialize_adk_model
from .agents import report_generator
from .report import display_report_in_browser

async def assess_code(target_path: str, user_id="explorer", session_id="explorer_session"):
    """Main execution function for code assessment workflow."""
    
    code_broker_app = App(
        name="code_broker",
        root_agent=report_generator,
        resumability_config=ResumabilityConfig(is_resumable=False),
    )

    initialize_adk_model()
    session_service = InMemorySessionService()
    memory_service = InMemoryMemoryService()

    # Create/Get session
    try:
        session = await session_service.create_session(
            session_id=session_id, app_name="code_broker", user_id=user_id
        )
    except:
        await session_service.get_session(
            session_id=session_id, app_name="code_broker", user_id=user_id
        )

    coding_runner = Runner(
        app=code_broker_app,
        session_service=session_service,
        memory_service=memory_service,
    )
    
    # Determine input type and generate filename
    if target_path.startswith("http"):
        obj_type = "repo"
        obj_name = target_path.split("/")[-1]
        query_text = f"provide a report for the repository at:{target_path}"
    else:
        obj_type = "file" if "." in target_path.split("/")[-1] else "dir"
        obj_name = target_path.split("/")[-1]
        query_text = f"provide a report for the code file/directory:{target_path}"
    
    filename = f"{obj_type}_{obj_name}_report.md"
    
    user_message = types.Content(role="user", parts=[types.Part(text=query_text)])

    print("🚀 Starting code assessment...")
    
    report_text = ""
    async for event in coding_runner.run_async(
        user_id=user_id, session_id=session_id, new_message=user_message
    ):
        if event.is_final_response() and event.content:
            if hasattr(event.content, 'parts'):
                text_parts = [p.text for p in event.content.parts if p.text]
                if text_parts:
                    report_text = '\n'.join(text_parts)
                    print("\n" + "="*60)
                    display_report_in_browser(report_text, filename=filename)
                    print("="*60)

    print("\n✅ Assessment complete!")

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage: code-broker <path_to_file_or_repo_url>")
        return
    
    target = sys.argv[1]
    asyncio.run(assess_code(target))

if __name__ == "__main__":
    main()