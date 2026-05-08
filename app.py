"""
Streamlit Frontend for Grover's Search Algorithm

Interactive web interface to explore quantum search with configurable parameters
and real-time visualizations.
"""

import streamlit as st
import matplotlib.pyplot as plt
from grover_search import (
    grover_search,
    get_most_probable,
    plot_histogram,
    draw_circuit,
    calculate_optimal_iterations
)
import io


# Page configuration
st.set_page_config(
    page_title="Grover's Search Algorithm",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


def generate_default_target(n_qubits):
    """Generate a default target bitstring for given number of qubits."""
    if n_qubits <= 3:
        return "1" * n_qubits
    else:
        # Create an interesting pattern for larger qubits
        return "10" * (n_qubits // 2) + "1" * (n_qubits % 2)


def plot_to_buffer(fig):
    """Convert matplotlib figure to bytes buffer for Streamlit display."""
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    return buf


def main():
    # Header
    st.title("🔍 Grover's Quantum Search Algorithm")
    st.markdown("""
    Explore Grover's algorithm - a quantum search algorithm that finds a target item
    in an unsorted database with **quadratic speedup** over classical search.
    """)

    # Sidebar - Algorithm Parameters
    st.sidebar.header("⚙️ Algorithm Parameters")

    # Number of qubits slider
    n_qubits = st.sidebar.slider(
        "Number of Qubits",
        min_value=1,
        max_value=6,
        value=3,
        help="Number of qubits determines the search space size (2^n states)"
    )

    # Display search space information
    search_space_size = 2 ** n_qubits
    st.sidebar.info(f"**Search Space:** {search_space_size} possible states")

    # Calculate and display optimal iterations
    optimal_iter = calculate_optimal_iterations(n_qubits)
    st.sidebar.info(f"**Optimal Iterations:** {optimal_iter}")

    # Target bitstring input
    default_target = generate_default_target(n_qubits)
    target_bitstring = st.sidebar.text_input(
        "Target Bitstring",
        value=default_target,
        max_chars=n_qubits,
        help=f"Enter a {n_qubits}-bit binary string (e.g., '101')"
    )

    # Validate target bitstring
    is_valid = (
        len(target_bitstring) == n_qubits and
        all(bit in '01' for bit in target_bitstring)
    )

    if not is_valid:
        st.sidebar.error(f"⚠️ Please enter a valid {n_qubits}-bit binary string (only 0s and 1s)")

    # Shots selector
    shots = st.sidebar.select_slider(
        "Number of Shots",
        options=[128, 256, 512, 1024, 2048, 4096, 8192],
        value=1024,
        help="Number of times to measure the quantum circuit"
    )

    # Advanced options
    with st.sidebar.expander("🔧 Advanced Options"):
        show_decomposed = st.checkbox(
            "Show decomposed circuit",
            value=False,
            help="Display circuit with basic gates instead of composite operators"
        )
        show_circuit_text = st.checkbox(
            "Show text circuit",
            value=False,
            help="Display text representation of the circuit"
        )

    # Run button
    run_button = st.sidebar.button(
        "🚀 Run Grover Search",
        type="primary",
        disabled=not is_valid,
        width='stretch'
    )

    # Add explanation section in sidebar
    with st.sidebar.expander("ℹ️ About Grover's Algorithm"):
        st.markdown("""
        **Grover's algorithm** provides quadratic speedup for unstructured search:

        - **Classical:** O(N) operations
        - **Quantum:** O(√N) operations

        **Key Components:**
        1. **Superposition:** Create equal probability for all states
        2. **Oracle:** Mark the target state
        3. **Diffusion:** Amplify target amplitude
        4. **Iteration:** Repeat ~π/4√N times
        """)

    # Main content area
    if run_button and is_valid:
        with st.spinner("🔄 Running quantum simulation..."):
            # Execute Grover's algorithm
            counts, circuit = grover_search(
                target_bitstring,
                shots=shots,
                return_circuit=True
            )

            # Get most probable result
            result, count, probability = get_most_probable(counts)

        # Success message
        success_icon = "✅" if result == target_bitstring else "⚠️"
        st.success(f"{success_icon} Quantum search complete!")

        # Results section
        st.header("📊 Results")

        # Create three columns for key metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                label="Target Bitstring",
                value=target_bitstring,
                help="The state we're searching for"
            )

        with col2:
            st.metric(
                label="Most Probable Result",
                value=result,
                delta="Match!" if result == target_bitstring else "No match",
                delta_color="normal" if result == target_bitstring else "inverse",
                help="The most frequently measured state"
            )

        with col3:
            st.metric(
                label="Success Probability",
                value=f"{probability:.1f}%",
                help=f"Found {count} times out of {shots} shots"
            )

        # Visualization section
        st.header("📈 Visualizations")

        # Create two columns for visualizations
        viz_col1, viz_col2 = st.columns(2)

        with viz_col1:
            st.subheader("Measurement Histogram")

            # Generate histogram
            from qiskit.visualization import plot_histogram as qiskit_plot_histogram
            fig = qiskit_plot_histogram(counts)
            ax = fig.gca()
            ax.set_title(f"Grover Search Results (Target: {target_bitstring})",
                        fontsize=12, fontweight='bold')

            # Highlight target
            if target_bitstring in counts:
                bars = ax.patches
                labels = [label.get_text() for label in ax.get_xticklabels()]
                if target_bitstring in labels:
                    target_idx = labels.index(target_bitstring)
                    if target_idx < len(bars):
                        bars[target_idx].set_color('green')
                        bars[target_idx].set_edgecolor('darkgreen')
                        bars[target_idx].set_linewidth(2)

            st.pyplot(fig)
            plt.close()

        with viz_col2:
            st.subheader("Quantum Circuit")

            # Generate circuit diagram
            try:
                # Create circuit without measurement for cleaner viz
                from qiskit import QuantumCircuit
                from grover_search import create_oracle, create_diffusion_operator

                qc_viz = QuantumCircuit(n_qubits)
                qc_viz.h(range(n_qubits))
                qc_viz.barrier()

                oracle = create_oracle(target_bitstring)
                diffusion = create_diffusion_operator(n_qubits)

                for i in range(optimal_iter):
                    qc_viz.append(oracle, range(n_qubits))
                    qc_viz.barrier()
                    qc_viz.append(diffusion, range(n_qubits))
                    if i < optimal_iter - 1:  # Don't add barrier after last iteration
                        qc_viz.barrier()

                if show_decomposed:
                    qc_viz = qc_viz.decompose()

                fig = qc_viz.draw('mpl', fold=-1 if n_qubits <= 3 else 20)
                st.pyplot(fig)
                plt.close()

            except Exception as e:
                st.warning(f"Could not render circuit diagram: {e}")
                st.text("Circuit (text representation):")
                st.code(qc_viz.draw('text'))

        # Optional text circuit
        if show_circuit_text:
            st.subheader("Circuit Text Representation")
            st.code(circuit.draw('text'), language=None)

        # Detailed measurements table
        st.header("📋 Detailed Measurement Results")

        # Sort counts by frequency
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        # Create a formatted table
        table_data = []
        for bitstring, count in sorted_counts:
            prob = (count / shots) * 100
            is_target = "✓" if bitstring == target_bitstring else ""
            table_data.append({
                "Bitstring": bitstring,
                "Count": count,
                "Probability": f"{prob:.2f}%",
                "Target": is_target
            })

        st.dataframe(
            table_data,
            width='stretch',
            hide_index=True
        )

        # Explanation section
        st.header("💡 What Just Happened?")

        success_rate = probability

        if success_rate > 90:
            explanation = f"""
            **Excellent Result! 🎉**

            The algorithm found the target state `{target_bitstring}` with {success_rate:.1f}% probability.
            This demonstrates the quantum advantage of Grover's algorithm:

            - Classical random search would find the target with only ~{100/search_space_size:.1f}% probability per try
            - Grover's algorithm achieves >{success_rate:.0f}% success rate in just {optimal_iter} iterations
            - This represents a **{search_space_size/(optimal_iter or 1):.1f}x speedup** over exhaustive classical search
            """
        elif success_rate > 70:
            explanation = f"""
            **Good Result! ✓**

            The algorithm found the target state `{target_bitstring}` with {success_rate:.1f}% probability.

            - With {optimal_iter} Grover iterations, we achieved much better than random chance ({100/search_space_size:.1f}%)
            - Small variations from ideal are normal due to quantum noise in simulation
            """
        else:
            explanation = f"""
            **Suboptimal Result**

            The most probable state was `{result}` ({success_rate:.1f}%), not the target `{target_bitstring}`.

            This can happen due to:
            - Quantum noise in simulation
            - Non-optimal number of iterations for this specific case
            - Statistical fluctuations (try increasing the number of shots)
            """

        st.markdown(explanation)

        # Algorithm steps
        with st.expander("🔬 Algorithm Steps Breakdown"):
            st.markdown(f"""
            **Step-by-step execution for {n_qubits}-qubit search:**

            1. **Initialization:** Apply Hadamard gates to create uniform superposition
               - All {search_space_size} states have equal amplitude of 1/√{search_space_size}

            2. **Oracle Application:** Mark the target state `{target_bitstring}`
               - Phase flip: |{target_bitstring}⟩ → -|{target_bitstring}⟩

            3. **Diffusion Operator:** Amplify the marked state's amplitude
               - Inversion about average: 2|s⟩⟨s| - I

            4. **Iteration:** Repeat steps 2-3 exactly **{optimal_iter} times**
               - Optimal count: ⌊π/4 × √{search_space_size}⌋ = {optimal_iter}

            5. **Measurement:** Measure all qubits {shots} times
               - Result: `{result}` with {probability:.1f}% probability
            """)

    else:
        # Initial state - show instructions
        st.info("""
        👈 **Configure the parameters in the sidebar and click "Run Grover Search" to begin!**

        Adjust the number of qubits, target bitstring, and measurement shots to explore
        how Grover's algorithm performs under different conditions.
        """)

        # Show example
        st.header("📚 Example: 3-Qubit Search")

        example_col1, example_col2 = st.columns(2)

        with example_col1:
            st.markdown("""
            **Setup:**
            - Search space: 8 states (000 to 111)
            - Target: 101
            - Optimal iterations: 2
            - Classical probability: 12.5% per guess
            - Grover probability: >90%
            """)

        with example_col2:
            st.markdown("""
            **How it works:**
            1. Start with equal superposition
            2. Oracle marks 101 with phase flip
            3. Diffusion amplifies 101's amplitude
            4. Repeat 2 times (optimal)
            5. Measure → find 101 with high probability
            """)

        # Show algorithm comparison
        st.header("⚡ Quantum vs Classical Search")

        import pandas as pd
        import numpy as np

        # Generate comparison data
        qubits_range = range(1, 11)
        comparison_data = []

        for n in qubits_range:
            N = 2 ** n
            classical_ops = N  # Need to check all states in worst case
            grover_ops = calculate_optimal_iterations(n)
            speedup = classical_ops / grover_ops if grover_ops > 0 else 1

            comparison_data.append({
                "Qubits": n,
                "Search Space": N,
                "Classical Steps": classical_ops,
                "Grover Steps": grover_ops,
                "Speedup": f"{speedup:.1f}x"
            })

        df = pd.DataFrame(comparison_data)
        st.dataframe(df, width='stretch', hide_index=True)

        st.caption("""
        As the search space grows, Grover's quantum advantage becomes more pronounced!
        For 10 qubits (1024 states), quantum search is ~40x faster than classical.
        """)


if __name__ == "__main__":
    main()
