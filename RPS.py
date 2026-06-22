import random
import cv2
import cvzone as cz
from cvzone.HandTrackingModule import HandDetector as hd
import time

cap = cv2.VideoCapture(0)
cap.set(3,640)
cap.set(4,480)

detector=hd(maxHands=1)
timer=0
score=[0,0]
startGame=False
stateResult=False

pTime = 0
run = True

while run:
    #Make out camera image
    imgBG=cv2.imread('CD/image/BG.png')
    success, img= cap.read()
    
    #Make our camera image smaller
    imgScaled=cv2.resize(img,(0,0),None,0.875,0.875)
    imgScaled=imgScaled[:,80:480]
    
    #Create Tracker
    hands,img=detector.findHands(imgScaled)
    
    #Main loop
    if startGame:
        if stateResult is False:
            timer = initialTime-(time.time()-setTime)
            cv2.putText(imgBG, str(int(timer)),(605,435),cv2.FONT_HERSHEY_PLAIN,6,(123,123,123),4)
            
            
            if timer < 0:
                stateResult=True
                timer=0
                
                if hands:
                    listMoves=[[0,1,1,0,0],[1,1,1,1,1],[0,0,0,0,0]]
                    playerMove=None
                    hand = hands[0]
                    fingers=detector.fingersUp(hand)
                    
                    randomNumber=random.randint(1,3)
                    imgAI=cv2.imread(f'CD/image/{randomNumber}.png',cv2.IMREAD_UNCHANGED)
                    imgBG = cz.overlayPNG(imgBG,imgAI,(149,310))
                    
                    if fingers==listMoves[0]:
                        playerMove=3
                    elif fingers==listMoves[1]:
                        playerMove=2
                    elif fingers==listMoves[2]:
                        playerMove=1
                    elif fingers==[0,1,1,0,1]:
                        playerMove=4
                    else:
                        playerMove=randomNumber
                    
                    if playerMove==4:
                        result='Win'
                        score[1]+=1
                    
                    elif randomNumber==playerMove:
                        result='Draw'

                    elif playerMove==1 and randomNumber==3:
                        result='Win!'
                        score[1]+=1
                    elif playerMove==2 and randomNumber==1:
                        result='Win!'
                        score[1]+=1
                    elif playerMove==3 and randomNumber==2:
                        result='Win!'
                        score[1]+=1
                    elif playerMove==2 and randomNumber==3:
                        result='Lost'
                        score[0]+=1
                    elif playerMove==1 and randomNumber==2:
                        result='Lost'
                        score[0]+=1
                    elif playerMove==3 and randomNumber==1:
                        result='Lost'
                        score[0]+=1
                    else:
                        result='none'
    
    if stateResult:
        imgBG = cz.overlayPNG(imgBG,imgAI,(149,310))
        cv2.putText(imgBG,f'{result}',(580,430),cv2.FONT_HERSHEY_PLAIN,4,(123,123,123),6)
    
    cv2.putText(imgBG,f'{score[0]}',(410,215),cv2.FONT_HERSHEY_PLAIN,4,(210,210,210),6)
    cv2.putText(imgBG,f'{score[1]}',(1112,215),cv2.FONT_HERSHEY_PLAIN,4,(210,210,210),6)
    print(score[1])
    
    cTime = time.time() #current time
    fps = 1/(cTime-pTime)
    pTime = cTime

    imgBG[234:654, 795:1195]=imgScaled
    #imgBG=cz.overlayPNG(imgBG, imgAI, (149,310))
    
    #FPS counter
    cv2.putText(img,f'FPS:{int(fps)}',(20,70),cv2.FONT_HERSHEY_PLAIN,3,(204,102,0),3)
    cv2.imshow('Rock Paper Scissors', imgBG)
    key = cv2.waitKey(1) #slowing down the game
    
    if key == ord('q'):
        run = False
    
    if key==ord('s'):
        startGame=True
        initialTime=4
        setTime=time.time()
        stateResult=False
        
    if key==ord('r'):
        startGame=True
        initialTime=4
        setTime=time.time()
        stateResult=False