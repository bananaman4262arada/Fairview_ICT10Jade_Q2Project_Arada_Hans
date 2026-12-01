from pyscript import document

def checkNum(e):
    document.getElementById("output1").innerHTML = ""
    Grade_7 = {"John Sahur", "Mon Seiur", "Entrepreneur Duer", "Air Shakur"}
    Grade_8 = {"Silver Stein", "Murder Klein", "Epstein Silvine", "Boy Moder"}
    Grade_9 = {"Hont Ton", "Won Ton", "Noodle Moodle", "Rooble Shooble"}
    Grade_10 = {"Swinging Thinging", "Minging Ringing", "Slipping Silking", "Flicking Midding"}

    num1 = document.getElementById("num1").value.strip()
    num2 = document.getElementById("num2").value.strip()
    NEWKID = {f"{num1} {num2}"}

    everywan = Grade_7 | Grade_8 | Grade_9 | Grade_10 | NEWKID
    howmany = len(everywan)
    justshow = ", ".join(sorted(everywan))

    message = f"<strong>Number of Members:</strong> {howmany}<br><strong>Names of Members:</strong> {justshow}"

    document.getElementById("output1").innerHTML = message