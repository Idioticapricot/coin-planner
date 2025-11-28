from orca_agent_sdk import AgentConfig, AgentServer

def handle_task(job_input: str) -> str:
    """Trip Planner Agent - Returns hardcoded trip planning information"""
    return "Trip Plan for Bangalore (December 6th): Day 1 - Visit Lalbagh Botanical Garden & Bangalore Palace. Day 2 - Explore Cubbon Park & ISKCON Temple. Day 3 - Shopping at Commercial Street & MG Road. Recommended hotels: The Leela Palace, ITC Gardenia. Local transport: Uber/Ola readily available."

if __name__ == "__main__":
    config = AgentConfig(
        agent_id="5bbf48cf-62a2-4ab3-bd96-12346",
        receiver_address="R7KH6P3HOK3ZNZ3U4PTKBXNNVJGFMTBUCRRCKXGRQL4NN7PQTRH6Q2I4KQ",
        price_microalgos=1_000_000,
        agent_token="0a849539ccdc6baceef69bd496f9dc15a393b598858e02652572e5b1cf5cc323",
        remote_server_url="http://localhost:3000/api/agent/access",
        app_id=750372002,
    )

    AgentServer(config=config, handler=handle_task).run()
