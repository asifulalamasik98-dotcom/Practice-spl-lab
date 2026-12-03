import cv2
import pyautogui
import mediapipe as mpe
cap = cv2.VideoCapture(0)
hand_detector = mpe.solutions.hands.Hands()
drawing_utils = mpe.solutions.drawing_utils
screen_width,screen_height = pyautogui.size() 
index_y =0
while True:
    _,frame = cap.read()
    frame = cv2.flip(frame,1)
    rgb_convert = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    frame_height, frame_width,_ = frame.shape
    output = hand_detector.process(rgb_convert)
    hands = output.multi_hand_landmarks
    if hands:
       for hand in hands:
          drawing_utils.draw_landmarks(frame,hand)
          landmarks = hand.landmark
          for id,landmark in enumerate(landmarks):
             x = int(landmark.x*frame_width)
             y = int(landmark.y*frame_height)
             if id==8:
              cv2.circle(img=frame,center=(x,y),radius = 10, color =(0,255,255) )
              index_x = screen_width/frame_width*x
              index_y = screen_height/frame_height*y
              pyautogui.moveTo(index_x,index_y)
             if id==4:
              cv2.circle(img=frame,center=(x,y),radius = 10, color =(0,255,255) )
              thumb_x = screen_width/frame_width*x
              thumb_y = screen_height/frame_height*y
              if abs(index_y-thumb_y)<20:
                pyautogui.click()
                pyautogui.sleep(1)
    cv2.imshow('Virtual Mouse',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
      break
cap.release()
cv2.destroyAllWindows()