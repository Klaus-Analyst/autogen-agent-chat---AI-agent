import asyncio
import os
import sys
from pathlib import Path


def ensure_project_python() -> None:
    project_python = Path(__file__).with_name(".venv") / "bin" / "python"
    current_python = Path(sys.executable).resolve()

    if not project_python.exists():
        return

    if current_python == project_python.resolve():
        return

    project_site_packages = sorted(
        (project_python.parent.parent / "lib").glob("python*/site-packages")
    )
    for site_packages in reversed(project_site_packages):
        sys.path.insert(0, str(site_packages))

    if project_site_packages:
        return

    os.execv(str(project_python), [str(project_python), __file__, *sys.argv[1:]])


ensure_project_python()

from decouple import config


def load_autogen_dependencies():
    try:
        from autogen_agentchat.agents import AssistantAgent
        from autogen_agentchat.teams import RoundRobinGroupChat
        from autogen_ext.models.openai import OpenAIChatCompletionClient
    except ModuleNotFoundError:
        project_lib = Path(__file__).resolve().with_name(".venv") / "lib"
        project_site_packages = sorted(project_lib.glob("python*/site-packages"))
        for site_packages in reversed(project_site_packages):
            sys.path.insert(0, str(site_packages))

        from autogen_agentchat.agents import AssistantAgent
        from autogen_agentchat.teams import RoundRobinGroupChat
        from autogen_ext.models.openai import OpenAIChatCompletionClient

    return AssistantAgent, RoundRobinGroupChat, OpenAIChatCompletionClient


def build_llm_config() -> dict:
    api_key = config("OPENAI_API_KEY", default="").strip()
    model = config("OPENAI_MODEL", default="gpt-4o").strip()

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing from .env")

    return {
        "api_key": api_key,
        "model": model,
        "temperature": 0,
        "timeout": 120,
    }


def build_model_client(client_class):
    return client_class(**build_llm_config())


async def main() -> None:
    AssistantAgent, RoundRobinGroupChat, OpenAIChatCompletionClient = load_autogen_dependencies()
    model_client = build_model_client(OpenAIChatCompletionClient)

    researcher = AssistantAgent(
        name="EngineeringLead",
        model_client=model_client,
        system_message=(
            "You are an engineering lead in an internal organization chat. "
            "The discussion is about building an internal AI assistant for HR and onboarding. "
            "Explain technical tradeoffs, HR data boundaries, integration points, delivery risks, "
            "and what the team would need to execute next."
        ),
    )

    product_manager = AssistantAgent(
        name="OperationsManager",
        model_client=model_client,
        system_message=(
            "You are an operations manager in the same organization. "
            "The initiative is an internal AI assistant for HR and onboarding. "
            "Turn technical details into a practical internal plan, call out stakeholders, "
            "timeline concerns, rollout sequencing, and end with clear next actions."
        ),
    )

    team = RoundRobinGroupChat(
        [researcher, product_manager],
        max_turns=2,
    )

    task = (
        "Simulate an internal organization discussion in an AutoGen group chat. "
        "Context: the company wants to roll out an internal AI assistant for HR and onboarding in Slack. "
        "The assistant should answer employee questions about leave policies, benefits, onboarding steps, required training, and where to find internal documents. "
        "EngineeringLead: explain the architecture approach, HR data/privacy concerns, ownership boundaries, and rollout risks. "
        "OperationsManager: convert that into an internal cross-functional plan with stakeholders, a phased rollout, and 3 concrete next steps."
    )

    result = await team.run(task=task)

    for message in result.messages:
        source = getattr(message, "source", "system")
        content = getattr(message, "content", str(message))
        print(f"\n{source}:\n{content}\n")

    await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
