def supervisor_agent(state):

    route = state.get(
        "route",
        "VECTORSTORE"
    )

    return {
        "next_step":route
    }