#For creativity this time I added a riddle where the user needs to type in the only correct answer without being given any options, so they need to think a lot haha
#if you choose MIDDLE, then GO you'll have three possible answers!!:)

print("\nPlease answer only with the words marked in CAPITAL letters. Type in only one word at a time.")
input("<press ENTER to continue>\n")
print("You wake up in a big and mysterious forest.")
input("<press ENTER to continue>\n")
frst_choice = input("What do you do? Do you follow the narrow but stoned PATH or through the MIDDLE of the woods? \n")
frst_choice = frst_choice.lower()

if frst_choice == "path":
    scnd_choice = input("\nAfter a few hours walking you're stopped by a thief!\nDo you FIGHT back or just RUNAWAY and try to hide from him? \n")
    scnd_choice = scnd_choice.lower()
    if scnd_choice == "fight":
        thrd_choice = input("\nSo, you think you can have a chance against him, great!\nWhat do you use to fight him? A SWORD or a BOW and arrow?? \n")
        thrd_choice = thrd_choice.lower()
        if thrd_choice == "sword":
            print("\nNooo! He turned out to be more talented than you with the sword!\nSadly you just died… hope you're luckier next time!\n")
            print("THANKS FOR PLAYING!!!:)")
        elif thrd_choice == "bow":
            print("\nThat’s it! An arrow right through the heart did the job!!\nYou’ve just freed the land from the Big Bad Thief,\nyou’re the biggest hero ever!\n")
            print("THANKS FOR PLAYING!!!:)")
        else:
            print("Oh, maybe we can play another time... thanks for trying though!")
    elif scnd_choice == "runaway":
        print("\nWhat a chicken!\nWell, I guess you just run and hide, no glory, no bravery, just surviving…\n")
        print("THANKS FOR PLAYING!!!:)")
    else:
        print("Oh, maybe we can play another time... thanks for trying though!")
elif frst_choice == "middle":
    scnd_choice = input("\nAfter a few hours walking you find a really old stone tower covered in vines and vegetation.\nDo you GO in or just WALK away? \n")
    scnd_choice = scnd_choice.lower()
    if scnd_choice == "go":
        thrd_choice = input ("\nGood choice! As you enter the tower you find a hall with two doors, one made of METAL\nand the other of red STONE, which one do you choose? Or you go up the STAIRS?? \n")
        thrd_choice = thrd_choice.lower()
        if thrd_choice == "metal":
            print("\nThe door creaks as you push it.\nInside you find a wizard that went missing a few weeks ago\nand he is being kept by an evil monster\nthat asks you to answer a riddle or else the wizard dies!")
            input("<press ENTER to continue>")
            answer = input("\n“Here’s the riddle” the monster says:\n“What has roots that nobody sees, is taller than trees,\nup, up, up it goes, and yet never grows?” \n")
            answer = answer.lower()
            if answer == "mountai" or "mountais":
                print("\n“Nooo!” growls the monster as he melts on the floor.\nThe wizard gives you thanks and a magical wand to help you with your job,\nnow your life will be way easier!!\n")
                print("THANKS FOR PLAYING!!!:)")
            else:
                print("\n“Hahaha! That’s not the answer!” says the monster right before eating the wizard.\nNow the monster ties you up…\nI guess you’ll need to wait for another hero to come to rescue you.\n")
                print("THANKS FOR PLAYING!!!:)")
        elif thrd_choice == "stone":
            print("\nThe door is even heavier than you thought!\nOnce you finish pushing it you find a big room full of gold and treasures!\nWell, I guess you’ll never get to work ever again haha!\n")
            print("THANKS FOR PLAYING!!!:)")
        elif thrd_choice == "stairs":
            print("\nAs you go up the stairs you feel the air get colder.\nYou reach the top os the tower and from there you can see how to go back home!\nNow you can see your family again!!\n")
            print("THANKS FOR PLAYING!!!:)")
        else:
            print("Oh, maybe we can play another time... thanks for trying though!")
    elif scnd_choice == "walk":
        print("\nInteresting choice… well I guess you don’t really enjoy exploring.\nYou just walk away and find your way back to civilization…\n\nand keep on with your boring life!\n")
        print("THANKS FOR PLAYING!!!:)")
else:
    print("Oh, maybe we can play another time... thanks for trying though!")