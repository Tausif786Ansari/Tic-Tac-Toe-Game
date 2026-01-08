import cv2
import numpy as np
#-------------Constants---------------------------
CIRCLE = []
CROSS = []
PLAYER1 = True
PLAYER2 = False
POINTS = []
WIN = None
GAMEOVER = False
CLOSE = False
START = True
#-------------Winner Checks-----------------------------
def CheckWinner():
    global CIRCLE,CROSS,WIN,GAMEOVER,frame
    if len(CIRCLE) == 3:
        #-----------------Vertical Wins-----------------------
        if (250,150) in CIRCLE and (350,150) in CIRCLE and (450,150) in CIRCLE:
            cv2.line(frame,(200,150),(500,150),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        elif (250,250) in CIRCLE and (350,250) in CIRCLE and (450,250) in CIRCLE:
            cv2.line(frame,(200,250),(500,250),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        elif (250,350) in CIRCLE and (350,350) in CIRCLE and (450,350) in CIRCLE:
            cv2.line(frame,(200,350),(500,350),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        #----------------Horizontal Wins------------------------
        elif (250,150) in CIRCLE and (250,250) in CIRCLE and (250,350) in CIRCLE:
            cv2.line(frame,(250,100),(250,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        elif (350,150) in CIRCLE and (350,250) in CIRCLE and (350,350) in CIRCLE:
            cv2.line(frame,(350,100),(350,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        elif (450,150) in CIRCLE and (450,250) in CIRCLE and (450,350) in CIRCLE:
            cv2.line(frame,(450,100),(450,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        #----------------Diagonal Wins-------------------------
        elif (250,150) in CIRCLE and (350,250) in CIRCLE and (450,350) in CIRCLE:
            cv2.line(frame,(200,100),(500,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
        elif (450,150) in CIRCLE and (350,250) in CIRCLE and (250,350) in CIRCLE:
            cv2.line(frame,(200,400),(500,100),(255,0,255),2,cv2.LINE_AA)
            WIN = 0
    if len(CROSS) == 3: 
        #------------------Vertical Wins--------------------------
        if (250,150) in CROSS and (350,150) in CROSS and (450,150) in CROSS:
            cv2.line(frame,(200,150),(500,150),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        elif (250,250) in CROSS and (350,250) in CROSS and (450,250) in CROSS:
            cv2.line(frame,(200,250),(500,250),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        elif (250,350) in CROSS and (350,350) in CROSS and (450,350) in CROSS:
            cv2.line(frame,(200,350),(500,350),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        #------------------Horizontal Wins-----------------------
        elif (250,150) in CROSS and (250,250) in CROSS and (250,350) in CROSS:
            cv2.line(frame,(250,100),(250,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        elif (350,150) in CROSS and (350,250) in CROSS and (350,350) in CROSS:
            cv2.line(frame,(350,100),(350,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        elif (450,150) in CROSS and (450,250) in CROSS and (450,350) in CROSS:
            cv2.line(frame,(450,100),(450,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        #----------------Diagonal Wins-------------------------
        elif (250,150) in CROSS and (350,250) in CROSS and (450,350) in CROSS:
            cv2.line(frame,(200,100),(500,400),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
        elif (450,150) in CROSS and (350,250) in CROSS and (250,350) in CROSS:
            cv2.line(frame,(200,400),(500,100),(255,0,255),2,cv2.LINE_AA)
            WIN = 1
    if WIN == 0 or WIN == 1:
        GAMEOVER = True
            
#-------------get Circle pts-----------------------------
def CirclePts(pts):
    global CIRCLE,PLAYER1,PLAYER2,POINTS
    CIRCLE.append(pts)
    if len(CIRCLE) > 3:
        POINTS.remove(CIRCLE[0])
        CIRCLE.pop(0)
    PLAYER1 = not PLAYER1
    PLAYER2 = not PLAYER2  
#-------------Get Cross pts------------------------------
def CrossPts(pts):
    global CROSS,PLAYER1,PLAYER2
    CROSS.append(pts)
    if len(CROSS) > 3:
        POINTS.remove(CROSS[0])
        CROSS.pop(0)
    PLAYER2 = not PLAYER2
    PLAYER1 = not PLAYER1
#-------------Draw Cross------------------------------
def DrawCross(pts):
    global frame
    x,y = pts
    cv2.line(frame,(x-15,y-15),(x+15,y+15),(0,0,255),2,cv2.LINE_AA)
    cv2.line(frame,(x+15,y-15),(x-15,y+15),(0,0,255),2,cv2.LINE_AA)
#-------------Function to draw Game Frame-------------
def DrawFrame():
    global frame
    #--------vertical lines------------
    cv2.line(frame,(300,100),(300,400),(0,255,0),2,cv2.LINE_AA)
    cv2.line(frame,(400,100),(400,400),(0,255,0),2,cv2.LINE_AA)
    #-------horizontal lines-----------
    cv2.line(frame,(200,200),(500,200),(0,255,0),2,cv2.LINE_AA)
    cv2.line(frame,(200,300),(500,300),(0,255,0),2,cv2.LINE_AA)
#-------------Draw Patterns-----------------------
def DrawPattern():
    global CIRCLE,CROSS,frame
    for i in range(len(CIRCLE)):
        cv2.circle(frame,CIRCLE[i],19,(0,0,255),2,cv2.LINE_AA)
    for i in range(len(CROSS)):
        DrawCross(CROSS[i])
#-------------Function for mousecallback--------------
def MouseCall(event,x,y,flag,user):
    global PLAYER1,PLAYER2,GAMEOVER,POINTS,CLOSE,CIRCLE,CROSS,WIN
    if not GAMEOVER:
        if event == cv2.EVENT_LBUTTONDOWN:
            if y >= 100 and y <= 200:
                if (250,150) not in POINTS:
                    if x >= 200 and x <= 300:
                        if PLAYER1:
                            CirclePts((250,150))
                        elif PLAYER2:
                            CrossPts((250,150))
                        POINTS.append((250,150))
                if (350,150) not in POINTS:
                    if x >= 300 and x <= 400:
                        if PLAYER1:
                            CirclePts((350,150))
                        elif PLAYER2:
                            CrossPts((350,150))
                        POINTS.append((350,150))
                if (450,150) not in POINTS:
                    if x >= 400 and x <= 500:
                        if PLAYER1:
                            CirclePts((450,150))
                        elif PLAYER2:
                            CrossPts((450,150))
                        POINTS.append((450,150))
            elif y >= 200 and y <= 300:
                if (250,250) not in POINTS:
                    if x >= 200 and x <= 300:
                        if PLAYER1:
                            CirclePts((250,250))
                        elif PLAYER2:
                            CrossPts((250,250))
                        POINTS.append((250,250))
                if (350,250) not in POINTS:
                    if x >= 300 and x <= 400:
                        if PLAYER1:
                            CirclePts((350,250))
                        elif PLAYER2:
                            CrossPts((350,250))
                        POINTS.append((350,250))
                if (450,250) not in POINTS:
                    if x >= 400 and x <= 500:
                        if PLAYER1:
                            CirclePts((450,250))
                        elif PLAYER2:
                            CrossPts((450,250))
                        POINTS.append((450,250))
            elif y >= 300 and y <= 400:
                if (250,350) not in POINTS:
                    if x >= 200 and x <= 300:
                        if PLAYER1:
                            CirclePts((250,350))
                        elif PLAYER2:
                            CrossPts((250,350))
                        POINTS.append((250,350))
                if (350,350) not in POINTS:
                    if x >= 300 and x <= 400:
                        if PLAYER1:
                            CirclePts((350,350))
                        elif PLAYER2:
                            CrossPts((350,350))
                        POINTS.append((350,350))
                if (450,350) not in POINTS:
                    if x >= 400 and x <= 500:
                        if PLAYER1:
                            CirclePts((450,350))
                        elif PLAYER2:
                            CrossPts((450,350))
                        POINTS.append((450,350))
                        
    elif GAMEOVER and event == cv2.EVENT_LBUTTONDOWN:
        # START button
        if 250 <= x <= 450 and 320 <= y <= 370:
            CIRCLE = []
            CROSS = []
            PLAYER1 = True
            PLAYER2 = False
            POINTS = []
            WIN = None
            GAMEOVER = False
        # END button
        if 250 <= x <= 450 and 390 <= y <= 440:
            CLOSE = True
#-------------Creating Video Object---------------
cv2.namedWindow("Tic Tac Toe",cv2.WINDOW_AUTOSIZE)
cv2.setMouseCallback("Tic Tac Toe",MouseCall)
frame = np.zeros((600,800,3),np.uint8)
#--------------Main Loop--------------------------
while not CLOSE:
    frame = (frame * 0).astype(np.uint8)
    if START:
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (800, 600), (0, 0, 0), -1)
        frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)
        
    if not START:
        DrawFrame()
        DrawPattern()
        if len(CIRCLE) == 3 or len(CROSS) == 3:
            CheckWinner()
    if GAMEOVER:
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (800, 600), (0, 0, 0), -1)
        frame = cv2.addWeighted(overlay, 0.6, frame, 0.4, 0)
        #-------------START button-------------------
        cv2.rectangle(frame, (250, 320), (450, 370), (0, 255, 0), -1)
        cv2.putText(frame, "RESTART", (300, 355),cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)
        #--------------END button---------------------
        cv2.rectangle(frame, (250, 390), (450, 440), (0, 0, 255), -1)
        cv2.putText(frame, "END", (320, 425),cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)
        #--------------Winners Name-------------------
        if WIN == 0:
            cv2.rectangle(frame,(250,250),(450,300),(0,255,0),-1,cv2.LINE_AA)
            cv2.putText(frame,'PLAYER-1 WINS',(260,290),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,0),2,cv2.LINE_AA)
        if WIN == 1:
            cv2.rectangle(frame,(250,250),(450,300),(0,255,0),-1,cv2.LINE_AA)
            cv2.putText(frame,'PLAYER-2 WINS',(260,290),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,0,0),2,cv2.LINE_AA)
    
    cv2.imshow("Tic Tac Toe",frame)
    if cv2.waitKey(1) == ord('q'):
        break
cv2.destroyAllWindows()


        