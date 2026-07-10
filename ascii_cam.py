import cv2
import os

COMPLEX_ASCII = " .:-=+*#%@B+=-:. "
ASCII_CHARS = list(COMPLEX_ASCII[::-1])

def main():
    cap= cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return  
    try: 
        while True: 
            ret, frame = cap.read()
            if not ret: 
                continue

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            gray_frame = cv2.equalizeHist(gray_frame)

            terminal_width = 180
            aspect_ratio = frame.shape[0] / frame.shape[1]
            terminal_height = int(terminal_width * aspect_ratio * 0.55)
            resized_frame = cv2.resize(gray_frame, (terminal_width, terminal_height))

            ascii_image = []
            num_chars = len(ASCII_CHARS)

            for row in resized_frame:
                ascii_row = ""
                for pixel_brightness in row:
                    #scale 0-255 to match our 0-69 characters
                    char_index = int((pixel_brightness / 255) * (num_chars - 1))
                    ascii_row += ASCII_CHARS[char_index]

                #Append the completed row to the ascii_image list    
                ascii_image.append(ascii_row)

            os.system('clear')
            print("\n".join(ascii_image))
        
    except KeyboardInterrupt:
        print("\nStopping Stream...")
    finally:
        cap.release()
        








#def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open video stream.")
        return  
    print("Camera is opened successfully. Press 'q' to quit.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                continue
            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            terminal_width =80

            aspect_ratio = frame.shape[0] / frame.shape[1]
            terminal_height = int(terminal_width * aspect_ratio * 0.55)

            resized_frame = cv2.resize(gray_frame, (terminal_width, terminal_height))

            os.system('clear')
            print(f"Successfully Capturing! Target resolution: {terminal_width}x{terminal_height}")
            print ("Successfully processed a frame. Ready for ASCII mapping!")
    
    except KeyboardInterrupt:
        print("\nStopping Streaming...")
    finally:
        cap.release()
        print("Camera released and windows destroyed.")

if __name__ == "__main__":
    main()