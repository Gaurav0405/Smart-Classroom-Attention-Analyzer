import sys
import os

# 🔥 Fix import paths (VERY IMPORTANT for evaluation)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
sys.path.append(BASE_DIR)

import cv2
import argparse
import csv
from detector import AttentionDetector
from dashboard.app import generate_graph


def main(video_path):
    # 🎥 Video source
    if video_path == "webcam":
        cap = cv2.VideoCapture(0)
    else:
        cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        return

    # 📊 FPS info
    fps = cap.get(cv2.CAP_PROP_FPS)
    print(f"Video FPS: {fps}")

    detector = AttentionDetector()

    # 📁 Output directory (portable)
    output_dir = os.path.join(BASE_DIR, "output")
    os.makedirs(output_dir, exist_ok=True)

    csv_path = os.path.join(output_dir, "results.csv")
    csv_file = open(csv_path, mode="w", newline="")
    writer = csv.writer(csv_file)
    writer.writerow(["frame", "status"])

    # Counters
    frame_id = 0
    attentive = 0
    sleeping = 0
    distracted = 0
    no_face = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 🔍 Detect state
        status = detector.detect(gray)

        # 📊 Count states
        if status == "Attentive":
            attentive += 1
        elif status == "Sleeping":
            sleeping += 1
        elif status == "Distracted":
            distracted += 1
        elif status == "No Face Detected":
            no_face += 1

        writer.writerow([frame_id, status])

        # 🎨 Display color
        if status == "Attentive":
            color = (0, 255, 0)
        elif status == "Distracted":
            color = (0, 255, 255)
        elif status == "Sleeping":
            color = (0, 0, 255)
        else:
            color = (200, 200, 200)

        # 🖥️ Display text
        cv2.putText(frame, status, (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        cv2.imshow("Smart Classroom Attention Analyzer", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

        frame_id += 1

    # 🔚 Cleanup
    cap.release()
    cv2.destroyAllWindows()
    csv_file.close()

    total = frame_id

    # 📊 Summary
    print("\n===== SESSION SUMMARY =====")
    print(f"Total Frames: {total}")
    print(f"Attentive: {attentive}")
    print(f"Distracted: {distracted}")
    print(f"Sleeping: {sleeping}")
    print(f"No Face Detected: {no_face}")

    # 🎯 Attention score
    if total == 0:
        attention_score = 0
    else:
        attention_score = (attentive / total) * 100

    print(f"Attention Score: {attention_score:.2f}%")

    # 📈 Generate graph
    graph_path = os.path.join(output_dir, "graph.png")
    generate_graph(csv_path, graph_path)

    print(f"\nGraph saved at: {graph_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Smart Classroom Attention Analyzer")
    parser.add_argument("--video", required=True,
                        help="Path to video file OR 'webcam'")
    args = parser.parse_args()

    main(args.video)