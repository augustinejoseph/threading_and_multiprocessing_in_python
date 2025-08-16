import threading
import time

# Function to simulate downloading an image
def download_image(image_name, duration):
    print(f"Starting download of {image_name}...")
    time.sleep(duration)  # Simulate time taken to download
    print(f"Finished downloading {image_name}!")

# Main program
def main():
    # List of images to download with their "download times"
    images = [
        ("cat.jpg", 3),
        ("dog.jpg", 5),
        ("bird.jpg", 2)
    ]

    # Create a list to store threads
    threads = []

    # Start time to measure total execution
    start_time = time.time()

    # Create and start a thread for each image
    for image_name, duration in images:
        thread = threading.Thread(target=download_image, args=(image_name, duration))
        threads.append(thread)
        thread.start()

    # Wait for all threads to finish
    for thread in threads:
        thread.join()

    # Calculate total time taken
    total_time = time.time() - start_time
    print(f"All downloads complete! Total time: {total_time:.2f} seconds")

# Run the program
if __name__ == "__main__":
    main()