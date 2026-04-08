import numpy as np
import pandas as pd
# Input Data

D = 12000   # Annual demand
S = 400     # Ordering cost
C = 120     # Unit cost

interest_rates = [0.06, 0.09, 0.12]


def classical_eoq(D, S, C, i):
    H = C * i
    return np.sqrt((2 * D * S) / H)

def modified_eoq(D, S, C, i):
    H_eff = C * (np.exp(i) - 1)
    return np.sqrt((2 * D * S) / H_eff)


# Calculations

results = [ ]

for i in interest_rates:
    eoq_classic = classical_eoq(D, S, C, i)
    eoq_modified = modified_eoq(D, S, C, i)
    
    results.append([
        i*100,
        round(eoq_classic, 2),
        round(eoq_modified, 2)
    ])

# Create table
df = pd.DataFrame(results, columns=[
    "Interest Rate (%)",
    "Classical EOQ",
    "Modified EOQ"
])

print("\nEOQ Comparison Table:\n")
print(df)