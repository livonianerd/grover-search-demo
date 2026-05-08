"""
Grover's Search Algorithm Implementation using Qiskit

This module implements Grover's quantum search algorithm to find a target
bitstring in an unsorted database with quadratic speedup over classical search.
"""

import math
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram as qiskit_plot_histogram


def calculate_optimal_iterations(n_qubits):
    """
    Calculate the optimal number of Grover iterations.

    For searching one item in N=2^n items, the optimal number of iterations
    is approximately (π/4)√N = (π/4)√(2^n)

    Args:
        n_qubits (int): Number of qubits in the circuit

    Returns:
        int: Optimal number of Grover iterations
    """
    N = 2 ** n_qubits
    optimal_iterations = math.floor(math.pi / 4 * math.sqrt(N))
    return optimal_iterations


def create_oracle(target_bitstring):
    """
    Create an oracle that marks the target bitstring.

    The oracle applies a phase flip to the target state by using a
    multi-controlled Z gate. It converts the target state |target⟩ to -|target⟩

    Args:
        target_bitstring (str): The target bitstring to search for (e.g., "101")

    Returns:
        QuantumCircuit: Oracle circuit that marks the target state
    """
    n_qubits = len(target_bitstring)
    oracle = QuantumCircuit(n_qubits, name='Oracle')

    # Apply X gates to flip qubits where target has '0'
    # This converts the search for target_bitstring into search for all 1s
    for i, bit in enumerate(target_bitstring):
        if bit == '0':
            oracle.x(i)

    # Apply multi-controlled Z gate (flips phase of |11...1⟩ state)
    # For n qubits, use MCZ on all qubits
    if n_qubits == 1:
        oracle.z(0)
    elif n_qubits == 2:
        oracle.cz(0, 1)
    else:
        # Multi-controlled Z gate using multi-controlled Pauli
        oracle.h(n_qubits - 1)
        oracle.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        oracle.h(n_qubits - 1)

    # Undo the X gates to restore original basis
    for i, bit in enumerate(target_bitstring):
        if bit == '0':
            oracle.x(i)

    return oracle


def create_diffusion_operator(n_qubits):
    """
    Create the Grover diffusion operator (inversion about average).

    The diffusion operator amplifies the amplitude of the target state.
    It performs the transformation: 2|s⟩⟨s| - I, where |s⟩ is the uniform
    superposition state.

    Args:
        n_qubits (int): Number of qubits

    Returns:
        QuantumCircuit: Diffusion operator circuit
    """
    diffusion = QuantumCircuit(n_qubits, name='Diffusion')

    # Apply Hadamard gates to all qubits
    diffusion.h(range(n_qubits))

    # Apply X gates to all qubits
    diffusion.x(range(n_qubits))

    # Apply multi-controlled Z gate
    if n_qubits == 1:
        diffusion.z(0)
    elif n_qubits == 2:
        diffusion.cz(0, 1)
    else:
        # Multi-controlled Z gate
        diffusion.h(n_qubits - 1)
        diffusion.mcx(list(range(n_qubits - 1)), n_qubits - 1)
        diffusion.h(n_qubits - 1)

    # Apply X gates to all qubits
    diffusion.x(range(n_qubits))

    # Apply Hadamard gates to all qubits
    diffusion.h(range(n_qubits))

    return diffusion


def get_most_probable(counts):
    """
    Extract the most probable measurement result from counts.

    Args:
        counts (dict): Measurement counts dictionary from quantum circuit execution

    Returns:
        tuple: (most_probable_bitstring, count, probability)

    Example:
        >>> counts = {'101': 950, '001': 50, '111': 24}
        >>> bitstring, count, prob = get_most_probable(counts)
        >>> print(f"Result: {bitstring} ({prob:.1f}%)")
        Result: 101 (92.8%)
    """
    if not counts:
        return None, 0, 0.0

    # Find the bitstring with maximum count
    most_probable_bitstring = max(counts, key=counts.get)
    count = counts[most_probable_bitstring]
    total_shots = sum(counts.values())
    probability = (count / total_shots) * 100

    return most_probable_bitstring, count, probability


def plot_histogram(counts, target=None, title="Grover Search Results", filename=None):
    """
    Plot a histogram of measurement results.

    Args:
        counts (dict): Measurement counts from quantum circuit execution
        target (str, optional): Target bitstring to highlight in the plot
        title (str): Title for the plot
        filename (str, optional): If provided, save plot to this file instead of displaying

    Example:
        >>> counts = grover_search("101", shots=1024)
        >>> plot_histogram(counts, target="101", filename="results.png")
    """
    fig = qiskit_plot_histogram(counts)

    # Customize the plot
    ax = fig.gca()
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel('Measurement Outcome', fontsize=12)
    ax.set_ylabel('Counts', fontsize=12)

    # Highlight the target bitstring if provided
    if target and target in counts:
        # Get all bars and highlight the target
        bars = ax.patches
        labels = [label.get_text() for label in ax.get_xticklabels()]
        if target in labels:
            target_idx = labels.index(target)
            if target_idx < len(bars):
                bars[target_idx].set_color('green')
                bars[target_idx].set_edgecolor('darkgreen')
                bars[target_idx].set_linewidth(2)

    plt.tight_layout()

    if filename:
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Histogram saved to {filename}")
    else:
        plt.show()

    plt.close()


def draw_circuit(target_bitstring, filename=None, decompose=False):
    """
    Draw the Grover search circuit for visualization.

    Args:
        target_bitstring (str): Target bitstring to create circuit for
        filename (str, optional): If provided, save circuit diagram to this file
        decompose (bool): If True, decompose the circuit to show basic gates

    Returns:
        QuantumCircuit: The circuit that was drawn

    Example:
        >>> circuit = draw_circuit("101", filename="circuit.png")
        >>> # Or display inline in Jupyter:
        >>> circuit = draw_circuit("101")
        >>> display(circuit.draw('mpl'))
    """
    n_qubits = len(target_bitstring)
    iterations = calculate_optimal_iterations(n_qubits)

    # Build the circuit (without measurement for cleaner visualization)
    qc = QuantumCircuit(n_qubits)
    qc.h(range(n_qubits))
    qc.barrier()

    oracle = create_oracle(target_bitstring)
    diffusion = create_diffusion_operator(n_qubits)

    for i in range(iterations):
        qc.append(oracle, range(n_qubits))
        qc.barrier()
        qc.append(diffusion, range(n_qubits))
        qc.barrier()

    # Add measurement for completeness
    qc.measure_all()

    # Decompose if requested to show all basic gates
    if decompose:
        qc = qc.decompose()

    # Draw the circuit
    try:
        fig = qc.draw('mpl', fold=-1)  # Don't fold the circuit

        if filename:
            plt.savefig(filename, dpi=300, bbox_inches='tight')
            print(f"Circuit diagram saved to {filename}")
            plt.close()
        else:
            plt.show()

    except Exception as e:
        print(f"Could not draw circuit with matplotlib: {e}")
        print("Falling back to text representation:")
        print(qc.draw('text'))

    return qc


def grover_search(target_bitstring, shots=1024, return_circuit=False):
    """
    Execute Grover's search algorithm to find a target bitstring.

    Args:
        target_bitstring (str): Target bitstring to search for (e.g., "101")
        shots (int): Number of measurement shots (default: 1024)
        return_circuit (bool): If True, return both counts and circuit

    Returns:
        dict or tuple: Measurement counts, or (counts, circuit) if return_circuit=True

    Example:
        >>> counts = grover_search("101", shots=1024)
        >>> print(counts)
        {'101': 1024}  # Ideally finds target with high probability

        >>> counts, circuit = grover_search("101", return_circuit=True)
    """
    n_qubits = len(target_bitstring)

    # Calculate optimal number of iterations
    iterations = calculate_optimal_iterations(n_qubits)

    # Create quantum circuit
    qc = QuantumCircuit(n_qubits, n_qubits)

    # Step 1: Initialize qubits in uniform superposition
    qc.h(range(n_qubits))
    qc.barrier()

    # Step 2: Apply Grover iteration (Oracle + Diffusion) repeatedly
    oracle = create_oracle(target_bitstring)
    diffusion = create_diffusion_operator(n_qubits)

    for i in range(iterations):
        # Apply oracle
        qc.append(oracle, range(n_qubits))
        qc.barrier()

        # Apply diffusion operator
        qc.append(diffusion, range(n_qubits))
        qc.barrier()

    # Step 3: Measure all qubits
    qc.measure(range(n_qubits), range(n_qubits))

    # Step 4: Execute circuit using AerSimulator
    # Decompose the circuit so AerSimulator can understand the custom gates
    qc_decomposed = qc.decompose()

    simulator = AerSimulator()
    job = simulator.run(qc_decomposed, shots=shots)
    result = job.result()
    counts = result.get_counts()

    if return_circuit:
        return counts, qc
    return counts


def main():
    """
    Demonstration of Grover's search algorithm with example targets.
    Showcases circuit drawing, histogram plotting, and result analysis.
    """
    # Example 1: Search for "101" in 3-qubit space
    print("=" * 60)
    print("Grover's Search Algorithm Demo")
    print("=" * 60)

    target = "101"
    print(f"\n[Example 1] Searching for target: {target}")
    print(f"Search space size: 2^{len(target)} = {2**len(target)} states")
    print(f"Optimal iterations: {calculate_optimal_iterations(len(target))}")

    # Run the search and get results with circuit
    counts, circuit = grover_search(target, shots=1024, return_circuit=True)

    # Use helper function to get most probable result
    result, count, prob = get_most_probable(counts)
    print(f"\n✓ Most probable result: {result} ({count}/1024 shots, {prob:.1f}%)")

    # Show all measurement results
    print(f"\nAll measurement results:")
    for bitstring, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        probability = count / 1024 * 100
        marker = "★" if bitstring == target else " "
        print(f"  {marker} {bitstring}: {count:4d} times ({probability:5.1f}%)")

    # Draw the circuit
    print(f"\nDrawing quantum circuit...")
    draw_circuit(target, filename=f"circuit_{target}.png")

    # Plot histogram
    print(f"Plotting measurement histogram...")
    plot_histogram(counts, target=target,
                   title=f"Grover Search for '{target}'",
                   filename=f"histogram_{target}.png")

    # Example 2: Search for "11" in 2-qubit space
    print("\n" + "=" * 60)
    target = "11"
    print(f"\n[Example 2] Searching for target: {target}")
    print(f"Search space size: 2^{len(target)} = {2**len(target)} states")
    print(f"Optimal iterations: {calculate_optimal_iterations(len(target))}")

    counts = grover_search(target, shots=1024)

    # Use helper function
    result, count, prob = get_most_probable(counts)
    print(f"\n✓ Most probable result: {result} ({count}/1024 shots, {prob:.1f}%)")

    print(f"\nAll measurement results:")
    for bitstring, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        probability = count / 1024 * 100
        marker = "★" if bitstring == target else " "
        print(f"  {marker} {bitstring}: {count:4d} times ({probability:5.1f}%)")

    # Generate visualizations for second example
    print(f"\nGenerating visualizations for '{target}'...")
    draw_circuit(target, filename=f"circuit_{target}.png")
    plot_histogram(counts, target=target,
                   title=f"Grover Search for '{target}'",
                   filename=f"histogram_{target}.png")

    print("\n" + "=" * 60)
    print("Demo complete! Check the generated PNG files for visualizations.")
    print("=" * 60)


if __name__ == "__main__":
    main()
