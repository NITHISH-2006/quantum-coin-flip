from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sys

def multi_coin_flip(num_qubits=2, num_flips=1000):
    # Create circuit with multiple qubits
    qc = QuantumCircuit(num_qubits, num_qubits)
    
    # Apply Hadamard to ALL qubits
    for i in range(num_qubits):
        qc.h(i)
    
    # Measure ALL qubits
    qc.measure(range(num_qubits), range(num_qubits))
    
    simulator = AerSimulator()
    job = simulator.run(qc, shots=num_flips)
    result = job.result()
    counts = result.get_counts()
    
    return counts, qc

# Command line: python multi_coin.py 2 1000
num_qubits = int(sys.argv[1]) if len(sys.argv) > 1 else 2
num_flips  = int(sys.argv[2]) if len(sys.argv) > 2 else 1000

counts, circuit = multi_coin_flip(num_qubits, num_flips)

print("=" * 40)
print(f"  {num_qubits}-COIN QUANTUM FLIP — {num_flips} flips")
print("=" * 40)

# Sort results nicely
for outcome, count in sorted(counts.items()):
    percent = count / num_flips * 100
    coins = ' '.join(['H' if b == '0' else 'T' for b in outcome])
    print(f"  {outcome}  ({coins})  :  {count}  ({percent:.1f}%)")

print("=" * 40)
print(f"\nExpected probability per outcome: {100/2**num_qubits:.1f}%")
print("\nCircuit Diagram:")
print(circuit.draw())

plot_histogram(counts)
plt.title(f"{num_qubits}-Coin Quantum Flip — {num_flips} flips")
plt.savefig("multi_results.png")
print("\nHistogram saved as multi_results.png")