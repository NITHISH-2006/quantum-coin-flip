from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys

def quantum_coin_flip(num_flips=1000):
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0, 0)
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=num_flips)
    result = job.result()
    counts = result.get_counts()
    
    return counts, qc

# Read from command line, default to 1000 if nothing given
num_flips = int(sys.argv[1]) if len(sys.argv) > 1 else 1000

counts, circuit = quantum_coin_flip(num_flips)

heads = counts.get('0', 0)
tails = counts.get('1', 0)
total = heads + tails

print("=" * 40)
print("   QUANTUM COIN FLIP SIMULATION")
print("=" * 40)
print(f"Total flips    : {total}")
print(f"Heads  |0⟩    : {heads}  ({heads/total*100:.1f}%)")
print(f"Tails  |1⟩    : {tails}  ({tails/total*100:.1f}%)")
print("=" * 40)
print("\nQuantum Circuit Diagram:")
print(circuit.draw())

plot_histogram(counts)
plt.title(f"Quantum Coin Flip — {total} flips")
plt.savefig("results.png")
print("\nHistogram saved as results.png")