import matplotlib.pyplot as plt
import pandas as pd
import os

def generate_graph(csv_path, output_path):
    
    # 🔥 Safety check
    if not os.path.exists(csv_path):
        print(f"Error: File not found -> {csv_path}")
        return

    df = pd.read_csv(csv_path)

    if df.empty:
        print("Error: CSV file is empty")
        return

    mapping = {
        "Attentive": 2,
        "Distracted": 1,
        "Sleeping": 0,
        "No Face Detected": -1
    }

    df["value"] = df["status"].map(mapping)
    df["value"] = df["value"].fillna(-1)

    plt.figure(figsize=(10,5))
    plt.plot(df["frame"], df["value"], linestyle='-')

    plt.yticks([-1,0,1,2], ["No Face", "Sleeping", "Distracted", "Attentive"])
    plt.xlabel("Frame")
    plt.ylabel("State")
    plt.title("Student Attention Analysis")
    plt.grid(True)

    plt.tight_layout()  # 🔥 important fix
    plt.savefig(output_path)
    plt.close()

    print(f"Graph saved successfully at: {output_path}")