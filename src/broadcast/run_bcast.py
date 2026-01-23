"""
Simulation runner for the broadcast algorithm

Run with: uv run run-bcast
Or: uv run python -m broadcast.run_bcast
"""

from datetime import timedelta
from pathlib import Path

from dapy.core import Asynchronous, Pid, Ring, System
from dapy.sim import Settings, Simulator

from .algo.algorithm import BroadcastAlgorithm, Start


def main() -> None:
    """Run the broadcast algorithm simulation."""

    system = System(
        topology=Ring.of_size(5),
        synchrony=Asynchronous(),
    )

    print("=" * 60)
    print("Distributed Algorithm Simulation")
    print("=" * 60)
    print("Topology: Ring of 5 processes")
    print(f"Synchrony: {type(system.synchrony).__name__}")
    print()

    algorithm = BroadcastAlgorithm(system)
    print(f"Algorithm: {algorithm.name}")
    print()

    settings = Settings(enable_trace=True)

    sim = Simulator.from_system(system, algorithm, settings=settings)
    sim.start()

    initiator = Pid(0)
    initial_event = Start(target=initiator)

    print(f"Initiating broadcast from process {initiator}")
    sim.schedule(event=initial_event)
    print()

    print("Running simulation...")
    sim.run_to_completion()
    print()

    traces_dir = Path("traces")
    traces_dir.mkdir(exist_ok=True)

    trace_file = traces_dir / "broadcast_trace.pkl"

    with open(trace_file, "wb") as f:
        assert sim.trace is not None
        f.write(sim.trace.dump_pickle())

    print("=" * 60)
    print("Simulation Complete!")
    print("=" * 60)
    print(f"Trace saved to: {trace_file}")
    print()
    print("Visualize with:")
    print(f"  dapyview {trace_file}")
    print()

    print("Statistics:")
    print(f"  Total events in trace: {len(sim.trace.events_list)}")
    print(f"  Simulation time: {sim.current_time}")
    print()


if __name__ == "__main__":
    main()
