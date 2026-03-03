# Quantum Coin Flip Simulation

I built this project because I wanted to understand quantum computing — not just read about it, but actually run something and see it work.

---

## Why I Built This

I kept hearing about quantum computing but everything I read was either too theoretical or too advanced. I wanted to start from the basics — something small enough to understand completely but real enough to actually mean something.

A coin flip felt like the right starting point. Everyone understands a coin flip. And it turns out a quantum coin flip is one of the best ways to see the difference between classical and quantum computing with your own eyes.

---

## What I Learned

Before this project I had no idea what a qubit was. I did not know what superposition meant beyond a vague definition. I definitely did not know you could simulate a quantum computer on a normal laptop.

That was the thing that surprised me most — you do not need special hardware to get started. You just need Python and a library called Qiskit. The simulation runs locally on your own machine.

Here is what I actually understand now after building this:

A classical computer generates random numbers using an algorithm called a Pseudo Random Number Generator. It looks random but it is not — it is completely predictable if you know the starting seed. Every random number your phone or laptop generates is technically fake randomness.

A qubit is different. When you put a qubit into superposition using a Hadamard gate, it genuinely exists as both 0 and 1 at the same time. Not pretending. Not approximately. Actually both. When you measure it, it collapses to one state randomly — and that randomness is not an algorithm. It comes from physics itself. Even in theory, nobody can predict the outcome before measurement.

That means the coin flip in this project is more truly random than anything a classical computer can produce on its own.

---

## How It Works

There are three things happening in this project:

**1. The Hadamard Gate**

A qubit starts in state zero. The Hadamard gate puts it into superposition — exactly 50% chance of becoming 0 (Heads) and 50% chance of becoming 1 (Tails). The math guarantees this perfectly.

**2. Measurement**

Once the Hadamard gate is applied, we measure the qubit. The superposition collapses. We get a 0 or a 1. This is the coin landing.

**3. Shots**

We repeat this 1000 times (or however many you want). Each run is completely independent. The results always come out close to 50/50 — and the more flips you run, the closer it gets to perfect. This is called the Law of Large Numbers.

The circuit looks like this:

```
     ┌───┐┌─┐
  q: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0
```

One qubit. One gate. One measurement. Simple as it gets — but the concept behind it goes very deep.

---

## What the Results Look Like

```
========================================
   QUANTUM COIN FLIP SIMULATION
========================================
Total flips    : 1000
Heads  |0⟩    : 510  (51.0%)
Tails  |1⟩    : 490  (49.0%)
========================================
```

Every run gives slightly different numbers. That is not a bug — that is exactly what real randomness looks like. If it were exactly 500/500 every single time that would actually be suspicious.

I also extended it to flip multiple coins at once:

```
========================================
  3-COIN QUANTUM FLIP — 3000 flips
========================================
  000  (H H H)  :  379  (12.6%)
  001  (H H T)  :  372  (12.4%)
  010  (H T H)  :  366  (12.2%)
  ...
========================================
Expected probability per outcome: 12.5%
```

With 3 qubits there are 8 possible outcomes and each lands at almost exactly 12.5%. Add one more qubit and the outcomes double again. This exponential scaling is the reason quantum computers are so powerful for certain problems.

---

## How to Run It

**Install dependencies:**
```bash
pip install qiskit qiskit-aer matplotlib
```

**Single coin flip (1000 flips by default):**
```bash
python coin_flip.py
```

**Choose how many flips:**
```bash
python coin_flip.py 5000
python coin_flip.py 50000
```

**Multiple coins:**
```bash
python multi_coin.py 2 1000
python multi_coin.py 3 3000
python multi_coin.py 4 5000
```

---

## What Is Next

This is the first project in a series I am building to learn quantum computing from the ground up. Next I am building a Quantum Random Number Generator, then working toward actual quantum algorithms.

I am a normal student figuring this out one project at a time. If you are also starting out and this helped you understand something, that is enough for me.

---

## Built With

- Python 3.13
- Qiskit 2.3.0
- Qiskit Aer 0.17.2
- Matplotlib 3.10.8