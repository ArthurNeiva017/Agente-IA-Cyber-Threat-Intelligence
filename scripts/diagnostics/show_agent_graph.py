
from pathlib import Path

from app.agent import CTIAgent


def main() -> None:

    agent = CTIAgent()

    mermaid = (
        agent.graph
        .get_graph()
        .draw_mermaid()
    )

    print(mermaid)

    output = Path(
        "docs/architecture/agent-graph.mmd"
    )

    output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    output.write_text(
        mermaid,
        encoding="utf-8",
    )

    print(
        f"\nGrafo exportado para: {output}"
    )


if __name__ == "__main__":
    main()
