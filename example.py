"""
Simple example demonstrating programmatic usage of the Grover search module.
"""

from grover_search import (
    grover_search,
    get_most_probable,
    plot_histogram,
    draw_circuit,
    calculate_optimal_iterations
)


def main():
    # Configure search parameters
    target = "101"
    shots = 1024

    print(f"Searching for: {target}")
    print(f"Optimal iterations: {calculate_optimal_iterations(len(target))}\n")

    # Run Grover's algorithm
    counts, circuit = grover_search(target, shots=shots, return_circuit=True)

    # Analyze results
    result, count, probability = get_most_probable(counts)

    print(f"Most probable result: {result}")
    print(f"Confidence: {probability:.1f}%")
    print(f"Counts: {count}/{shots} shots\n")

    # Show all results
    print("All measurements:")
    for bitstring, c in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        prob = (c / shots) * 100
        print(f"  {bitstring}: {c:4d} ({prob:5.1f}%)")

    # Generate visualizations
    print("\nGenerating visualizations...")
    plot_histogram(counts, target=target, filename="example_histogram.png")
    draw_circuit(target, filename="example_circuit.png")

    print("\n✓ Done! Check example_histogram.png and example_circuit.png")


if __name__ == "__main__":
    main()
