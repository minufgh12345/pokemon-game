
money=0
choicenumber=6
va=1
va=1000
win=0
lose=0
tie=0
import time
import random
def onebyone(s):
    for i in s:
        print(i, end="")
        time.sleep(0.5)
    print()

hello=input("규칙?(y/n)")
if hello=="y":
    print("이 게임은 총 3레벨로, 한 레벨은 두 라운드로 이루어져있습니다.\n두 라운드 중간에는 hp가 안 리셋되지만, 새로운 레벨에서는 hp가 리셋됩니다.")
    print("-계속하려면 아무거나 입력-")
    input("----->")

        
while va>999:
    win=0
    lose=0
    tie=0

    la=0
    while not la=="p":
        print("돈:",money)

        print("업그레이드 선택지 개수(ex. 6개 입력->7개)===1500원-->u")
        print("시작-------------------------------------------->p")
        la=input("----->")
        if la=="u" and money>4999:
            money=money-5000
            choicenumber=choicenumber+1
        
    time.sleep(0.4)
    for i in range(1,4):
        hp=2
        monsterhp=4

        for v in range(1,3):
            print("LEVEL", i)
            print("--------------------------------------------")
            print("ROUND", v)
            
            
            playeroption=input(f"1=회복 2=공격 {choicenumber} 개를 순서대로 입력하세요.(ex.111222): ")
            
            if len(playeroption)==choicenumber:

                time.sleep(1)

                print("당신은 회복 ", playeroption.count("1"),"번을 했습니다.")
                hp=hp+(playeroption.count("1"))

                if hp>6:
                    hp=6

                time.sleep(1)

                print("hp=",hp)
                print("pokemon hp=",monsterhp)

                plusmonsterhp=random.randint(1,3)
                time.sleep(1)


                print("포켓몬은 ",plusmonsterhp,"번 회복을 했습니다.")
                monsterhp=monsterhp+plusmonsterhp

                if monsterhp > 5:
                    monsterhp = 5

                print("pokemon hp=",monsterhp)

                time.sleep(2)

                print("당신은 공격 ",playeroption.count("2"),"번을 했습니다.")
                monsterhp=monsterhp-(playeroption.count("2"))

                time.sleep(1)

                print("hp=",hp)
                print("pokemon hp=",monsterhp)

                minusplayerhp=random.randint(1,4)

                time.sleep(2)

                print("포켓몬은 ",minusplayerhp,"번 공격 했습니다.")

                hp=hp-minusplayerhp

                if hp<1:
                    hp=0

                if monsterhp<1:
                    monsterhp=0

                time.sleep(1)

                print("hp=",hp)
                print("pokemon hp=",monsterhp)

                time.sleep(1)
            else:
                print("숫자",choicenumber,"개를 입력해주세요.")
                

        # 승패 판정
        if monsterhp>0 and hp>0:
            tie=tie+1
            onebyone("무승부")

        elif monsterhp<1 and hp>0:
            win=win+1
            onebyone("승리")

        elif hp<1 and monsterhp>0:
            lose=lose+1
            onebyone("패배")

        else:
            tie=tie+1
            onebyone("무승부")

            
            
    winyay=win*1000
    tieyay=tie*500
    yay=winyay+tieyay
    print("이긴 횟수: ", win)
    print("진 횟수: ",lose)
    print("무승부: ",tie)
    print("+",yay,"원!")
    money=money+yay
    time.sleep(3)
