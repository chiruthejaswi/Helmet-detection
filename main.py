import os
from PIL import Image, ImageDraw
from inference_sdk import InferenceHTTPClient

# Roboflow setup
CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="wvdhZMAjK7lGDB1F6Dcy"
)

# Input and output folders
input_folder = "test_images"
output_folder = "results"
os.makedirs(output_folder, exist_ok=True)

# Loop over all images in test_images
for filename in os.listdir(input_folder):
    if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    image_path = os.path.join(input_folder, filename)

    try:
        # Check image is valid
        with Image.open(image_path) as img:
            img.verify()
    except:
        print(f"❌ Skipping invalid image: {filename}")
        continue

    # Run inference
    result = CLIENT.infer(image_path, model_id="helmet-detection-dhjb9/1")
    print(f"🔍 Processed: {filename} — {len(result['predictions'])} detections")

    # Draw predictions
    img = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(img)

    for pred in result["predictions"]:
        x, y = pred["x"], pred["y"]
        w, h = pred["width"], pred["height"]
        class_name = pred["class"]
        confidence = pred["confidence"]

        left = x - w / 2
        top = y - h / 2
        right = x + w / 2
        bottom = y + h / 2

        draw.rectangle([left, top, right, bottom], outline="red", width=3)
        draw.text((left, top - 10), f"{class_name} ({confidence:.2f})", fill="red")

    # Save annotated image
    out_path = os.path.join(output_folder, filename)
    img.save(out_path)

print("✅ All images processed! Check the 'results/' folder.")


import csv

log_file = "violations.csv"
with open(log_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Image", "Class", "Confidence", "X", "Y", "Width", "Height"])

    for filename in os.listdir(output_folder):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        image_path = os.path.join(output_folder, filename)
        result = CLIENT.infer(image_path, model_id="helmet-detection-dhjb9/1")

        for pred in result["predictions"]:
            if pred["class"] == "Without Helmet":
                writer.writerow([
                    filename,
                    pred["class"],
                    round(pred["confidence"], 2),
                    int(pred["x"]),
                    int(pred["y"]),
                    int(pred["width"]),
                    int(pred["height"])
                ])
print(f"📝 Violation log saved to {log_file}")


helmet_count = 0
no_helmet_count = 0

for filename in os.listdir(output_folder):
    if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    image_path = os.path.join(output_folder, filename)
    result = CLIENT.infer(image_path, model_id="helmet-detection-dhjb9/1")

    for pred in result["predictions"]:
        if pred["class"] == "Without Helmet":
            no_helmet_count += 1
        else:
            helmet_count += 1

print(f"📊 Helmet detections: {helmet_count}")
print(f"📊 No Helmet violations: {no_helmet_count}")


