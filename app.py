from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        health=10
        # gets name from user

        if request.form.get("start") == "begin":
            # takes you to the next page after pressing begin
            return render_template("begin.html", name=name, health=health)
    else:
        return render_template("index.html")

@app.route("/begin",methods=["POST"])
def begin():
    if request.method== "POST":
        name= request.form.get("name")
        health=int(request.form.get("health"))
        route=request.form.get("route")

        if route == "left":
            return render_template("left.html", name=name, route= route, health=health)
        if route =="right":
            health = max(0, health - 1)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("right.html", name=name, route=route, health=health)
        else: return render_template("begin.html", name=name, route=route, health=health)

@app.route("/left",methods=["POST"])
def left():
    if request.method== "POST":
        name= request.form.get("name")
        health=int(request.form.get("health"))
        left_path=request.form.get("left_path")
        if left_path == "cabin":
            return render_template("cabin.html", name=name, left_path= left_path, health=health)
        if left_path=="woods":
            return render_template("woods.html", name=name, left_path=left_path, health=health)
        else: return render_template("left.html", name=name, left_path=left_path, health=health)


@app.route("/right",methods=["POST"])
def right():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        right_path=request.form.get("right_path")
        if right_path == "cabin_bad":
            return render_template("cabin.html", name=name, right_path= right_path, health=health)
        if right_path=="woods_bad":
            return render_template("woods.html", name=name, right_path=right_path, health=health)
        else: return render_template("right.html", name=name, right_path=right_path, health=health)

@app.route("/cabin",methods=["POST"])
def cabin():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        answer1 = request.form.get("answer1")
        answer2 = request.form.get("answer2")
        answer3 = request.form.get("answer3")
        answer4 = request.form.get("answer4")
        answer5 = request.form.get("answer5")
        answer6 = request.form.get("answer6")

        correct_answers = ["True", "False", "False",
                   "False", "True", "True"]

        player_answers = [
            answer1, answer2, answer3,
            answer4, answer5, answer6
        ]

        if player_answers == correct_answers:
            # all answers are correct
            return render_template("inside_cabin.html", name=name, health=health)
        else:
            # at least one answer is incorrect
            health = max(0, health - 1)
            return render_template("woods_from_cabin.html", name=name, health=health)

@app.route("/woods",methods=["POST"])
def woods():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack1=request.form.get("attack1")
        if attack1 == "1":
            return render_template("woods_attack2.html", name=name, attack1= attack1, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack2_failed.html", name=name, attack1=attack1, health=health)

@app.route("/woods2",methods=["POST"])
def woods2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack2=request.form.get("attack2")
        if attack2 == "10":
            return render_template("woods_attack3.html", name=name, attack2= attack2, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack3_failed.html", name=name, attack2=attack2, health=health)

@app.route("/woods2fail",methods=["POST"])
def woods2fail():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack2=request.form.get("attack2")
        if attack2 == "10":
            return render_template("woods_attack3.html", name=name, attack2=attack2, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack3_failed.html", name=name, attack2=attack2, health=health)

@app.route("/woods3",methods=["POST"])
def woods3():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack3=request.form.get("attack3")
        if attack3 == "7":
            return render_template("woods_attack4.html", name=name, attack3= attack3, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack4_failed.html", name=name, attack3=attack3, health=health)

@app.route("/woods3fail",methods=["POST"])
def woods3fail():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack3=request.form.get("attack3")
        if attack3 == "7":
            return render_template("woods_attack4.html", name=name, attack3= attack3, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack4_failed.html", name=name, attack3=attack3, health=health)

@app.route("/woods4",methods=["POST"])
def woods4():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack4=request.form.get("attack4")
        if attack4 == "9":
            return render_template("wolf_dead.html", name=name, attack4= attack4, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_wolf.html", name=name, attack4=attack4, health=health)

@app.route("/woods4fail",methods=["POST"])
def woods4fail():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack4=request.form.get("attack4")
        if attack4 == "9":
            return render_template("wolf_dead.html", name=name, attack4= attack4, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_wolf.html", name=name, attack4=attack4, health=health)

@app.route("/wolf_dead",methods=["POST"])
def wolf_dead():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        day2=request.form.get("day2")
        if day2 == "continue":
            return render_template("fork.html", name=name, day2= day2, health=health)
        else:
            return render_template("wolf_dead.html", name=name, day2=day2, health=health)

@app.route("/woods_from_cabin",methods=["POST"])
def woods_from_cabin():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        attack1=request.form.get("attack1")
        if attack1 == "1":
            return render_template("woods_attack2.html", name=name, attack1= attack1, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("woods_attack2_failed.html", name=name, attack1=attack1, health=health)

@app.route("/inside_cabin",methods=["POST"])
def inside_cabin():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        day2=request.form.get("day2")
        if day2 == "continue":
            return render_template("fork.html", name=name, day2= day2, health=health)
        else:
            return render_template("inside_cabin.html", name=name, day2=day2, health=health)

@app.route("/fork",methods=["POST"])
def fork():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        fork=request.form.get("fork")
        if fork == "left_fork":
            return render_template("left_fork.html", name=name, fork=fork, health=health)
        if fork=="right_fork":
            health = max(0, health - 1)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("right_fork.html", name=name, fork=fork, health=health)
        else: return render_template("fork.html", name=name, health=health)

@app.route("/right_fork",methods=["POST"])
def right_fork():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        hexattack1=request.form.get("hexattack1")
        if hexattack1 == "D7A":
            return render_template("hexattack2.html", name=name, hexattack1=hexattack1, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_frog.html", name=name, health=health)

@app.route("/hexattack2",methods=["POST"])
def hexattack2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        hexattack2=request.form.get("hexattack2")
        if hexattack2 == "155E":
            return render_template("hexattack3.html", name=name, hexattack2=hexattack2, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_frog.html", name=name, health=health)

@app.route("/hexattack3",methods=["POST"])
def hexattack3():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        hexattack3=request.form.get("hexattack3")
        if hexattack3 == "1110":
            return render_template("defeated_frog.html", name=name, hexattack3=hexattack3, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_frog.html", name=name, health=health)

@app.route("/defeated_frog",methods=["POST"])
def defeated_frog():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        river=request.form.get("river")
        if river == "approach":
            return render_template("river.html", name=name, river=river, health=health)
        else:
            return render_template("defeated_frog.html", name=name, river=river, health=health)

@app.route("/left_fork",methods=["POST"])
def left_fork():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        twosattack1=request.form.get("twosattack1")
        if twosattack1 == "100111":
            return render_template("twosattack2.html", name=name, twosattack1= twosattack1, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("twosattack2_fail.html", name=name, twosattack1=twosattack1, health=health)

@app.route("/twosattack2",methods=["POST"])
def twosattack2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        twosattack2=request.form.get("twosattack2")
        if twosattack2 == "110010":
            return render_template("twosattack3.html", name=name, twosattack2=twosattack2, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("twosattack3_fail.html", name=name, twosattack2=twosattack2, health=health)

@app.route("/twosattack2_fail",methods=["POST"])
def twosattack2_fail():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        twosattack2=request.form.get("twosattack2")
        if twosattack2 == "110010":
            return render_template("twosattack3.html", name=name, twosattack2=twosattack2, health=health)
        else:
            health = max(0, health - 2)
            if health == 0:
                return render_template("died.html", name=name, health=health)
            return render_template("twosattack3_fail.html", name=name, twosattack2=twosattack2, health=health)


@app.route("/twosattack3",methods=["POST"])
def twosattack3():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        twosattack3=request.form.get("twosattack3")
        if twosattack3 == "101110":
            return render_template("defeated_cobra.html", name=name, twosattack3=twosattack3, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_cobra.html", name=name, twosattack3=twosattack3, health=health)

@app.route("/twosattack3_fail",methods=["POST"])
def twosattack3_fail():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        twosattack3=request.form.get("twosattack3")
        if twosattack3 == "101110":
            return render_template("defeated_cobra_2.html", name=name, twosattack3=twosattack3, health=health)
        else:
            health = max(0, health - 10)
            return render_template("death_by_cobra.html", name=name, twosattack3=twosattack3, health=health)

@app.route("/defeated_cobra",methods=["POST"])
def defeated_cobra():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        river=request.form.get("river")
        if river == "approach":
            return render_template("river.html", name=name, river=river, health=health)
        else:
            return render_template("defeated_cobra.html", name=name, river=river, health=health)

@app.route("/defeated_cobra_2",methods=["POST"])
def defeated_cobra_2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        river=request.form.get("river")
        if river == "approach":
            return render_template("river.html", name=name, river=river, health=health)
        else:
            return render_template("defeated_cobra.html", name=name, river=river, health=health)

@app.route("/river",methods=["POST"])
def river():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        stone1 = request.form.get("stone1")
        stone2 = request.form.get("stone2")
        stone3 = request.form.get("stone3")

        correct_answers = {"opal", "sapphire"}

        player_answers = {stone1, stone2, stone3}
        player_answers.discard("") #removes the blank answer if they only put 2 stones

        if player_answers == correct_answers:
            return render_template("bridge.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("river2.html", name=name, health=health)

@app.route("/river2",methods=["POST"])
def river2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        stone1 = request.form.get("stone1")
        stone2 = request.form.get("stone2")
        stone3 = request.form.get("stone3")

        correct_answers = {"opal", "sapphire"}

        player_answers = {stone1, stone2, stone3}
        player_answers.discard("") #removes the blank answer if they only put 2 stones

        if player_answers == correct_answers:
            return render_template("bridge.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("river2.html", name=name, health=health)

@app.route("/bridge",methods=["POST"])
def bridge():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        arrived=request.form.get("arrived")
        if arrived == "enter":
            return render_template("finding.html", name=name, arrived=arrived, health=health)
        else:
            return render_template("bridge.html", name=name, arrived=arrived, health=health)

@app.route("/finding",methods=["POST"])
def finding():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        option1 = request.form.get("option1")
        option2 = request.form.get("option2")
        option3 = request.form.get("option3")

        correct_answers = ["exists", "and", "and"]

        player_answers = [option1, option2, option3]

        if player_answers == correct_answers:
            return render_template("finding2.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finding_wrong.html", name=name, health=health)

@app.route("/finding_wrong",methods=["POST"])
def finding_wrong():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        option1 = request.form.get("option1")
        option2 = request.form.get("option2")
        option3 = request.form.get("option3")

        correct_answers = ["exists", "and", "and"]

        player_answers = [option1, option2, option3]

        if player_answers == correct_answers:
            return render_template("finding2.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finding_wrong.html", name=name, health=health)

@app.route("/finding2",methods=["POST"])
def finding2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        findoption1 = request.form.get("findoption1")
        findoption2 = request.form.get("findoption2")
        findoption3 = request.form.get("findoption3")

        correct_answers = ["unique", "within", "knows"]

        player_answers = [findoption1, findoption2, findoption3]

        if player_answers == correct_answers:
            return render_template("finale.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finding2_wrong.html", name=name, health=health)

@app.route("/finding2_wrong",methods=["POST"])
def finding2_wrong():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        findoption1 = request.form.get("findoption1")
        findoption2 = request.form.get("findoption2")
        findoption3 = request.form.get("findoption3")

        correct_answers = ["unique", "within", "knows"]

        player_answers = [findoption1, findoption2, findoption3]

        if player_answers == correct_answers:
            return render_template("finale.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finding2_wrong.html", name=name, health=health)

@app.route("/finale",methods=["POST"])
def finale():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")

        correct_answers = ["you", "and", "you"]

        player_answers = [finale1, finale2, finale3]

        if player_answers == correct_answers:
            return render_template("finale2.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale_wrong.html", name=name, health=health)

@app.route("/finale_wrong",methods=["POST"])
def finale_wrong():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")

        correct_answers = ["you", "and", "you"]

        player_answers = [finale1, finale2, finale3]

        if player_answers == correct_answers:
            return render_template("finale2.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale_wrong.html", name=name, health=health)

@app.route("/finale2",methods=["POST"])
def finale2():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")
        finale4 = request.form.get("finale4")
        finale5 = request.form.get("finale5")
        finale6 = request.form.get("finale6")

        correct_answers = ["forall", "x", "and", "x", "implication", "xking"]

        player_answers = [finale1, finale2, finale3, finale4, finale5, finale6]

        if player_answers == correct_answers:
            return render_template("finale3.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale2_wrong.html", name=name, health=health)

@app.route("/finale2_wrong",methods=["POST"])
def finale2_wrong():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")
        finale4 = request.form.get("finale4")
        finale5 = request.form.get("finale5")
        finale6 = request.form.get("finale6")

        correct_answers = ["forall", "x", "and", "x", "implication", "xking"]

        player_answers = [finale1, finale2, finale3, finale4, finale5, finale6]

        if player_answers == correct_answers:
            return render_template("finale3.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale2_wrong.html", name=name, health=health)

@app.route("/finale3",methods=["POST"])
def finale3():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")
        finale4 = request.form.get("finale4")
        finale5 = request.form.get("finale5")
        finale6 = request.form.get("finale6")
        finale7 = request.form.get("finale7")
        finale8 = request.form.get("finale8")

        correct_answers = ["false", "true", "true", "true", "true", "true", "true", "true"]

        player_answers = [finale1, finale2, finale3, finale4, finale5, finale6, finale7, finale8]

        if player_answers == correct_answers:
            if health<=5:
                return render_template("the_end_bad.html", name=name, health=health)
            if health==10:
                return render_template("the_end_good.html", name=name, health=health)
            else:
                return render_template("the_end_neutral.html", name=name, health=health)
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale3_wrong.html", name=name, health=health)

@app.route("/finale3_wrong",methods=["POST"])
def finale3_wrong():
    if request.method== "POST":
        name= request.form.get("name")
        health = int(request.form.get("health"))
        finale1 = request.form.get("finale1")
        finale2 = request.form.get("finale2")
        finale3 = request.form.get("finale3")
        finale4 = request.form.get("finale4")
        finale5 = request.form.get("finale5")
        finale6 = request.form.get("finale6")
        finale7 = request.form.get("finale7")
        finale8 = request.form.get("finale8")

        correct_answers = ["false", "true", "true", "true", "true", "true", "true", "true"]

        player_answers = [finale1, finale2, finale3, finale4, finale5, finale6, finale7, finale8]

        if player_answers == correct_answers:
            if health<=5:
                return render_template("the_end_bad.html", name=name, health=health)
            if health==10:
                return render_template("the_end_good.html", name=name, health=health)
            else:
               return render_template("the_end_neutral.html", name=name, health=health)  
        else:
            health = max(0, health - 1)
            if health == 0:
                            return render_template("died.html", name=name, health=health)
            return render_template("finale3_wrong.html", name=name, health=health)