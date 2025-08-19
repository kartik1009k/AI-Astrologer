def get_zodiac_sign(dob):
    m, d = dob.month, dob.day
    if (m==3 and d>=21) or (m==4 and d<=19): return "Aries"
    if (m==4 and d>=20) or (m==5 and d<=20): return "Taurus"
    if (m==5 and d>=21) or (m==6 and d<=20): return "Gemini"
    if (m==6 and d>=21) or (m==7 and d<=22): return "Cancer"
    if (m==7 and d>=23) or (m==8 and d<=22): return "Leo"
    if (m==8 and d>=23) or (m==9 and d<=22): return "Virgo"
    if (m==9 and d>=23) or (m==10 and d<=22): return "Libra"
    if (m==10 and d>=23) or (m==11 and d<=21): return "Scorpio"
    if (m==11 and d>=22) or (m==12 and d<=21): return "Sagittarius"
    if (m==12 and d>=22) or (m==1 and d<=19): return "Capricorn"
    if (m==1 and d>=20) or (m==2 and d<=18): return "Aquarius"
    return "Pisces"

def life_path_number(dob):
    s = sum(int(x) for x in dob.strftime("%Y%m%d"))
    while s > 9 and s not in (11,22):
        s = sum(int(x) for x in str(s))
    return s

def give_traits(sign):
    if sign == "Aries":
        return "Bold, energetic, sometimes impatient."
    if sign == "Taurus":
        return "Stable, practical, can be stubborn."
    if sign == "Gemini":
        return "Curious, talkative, loves variety."
    if sign == "Cancer":
        return "Caring, emotional, protective."
    if sign == "Leo":
        return "Confident, creative, likes attention."
    if sign == "Virgo":
        return "Detail-oriented, helpful, critical."
    if sign == "Libra":
        return "Balanced, diplomatic, indecisive."
    if sign == "Scorpio":
        return "Focused, intense, secretive."
    if sign == "Sagittarius":
        return "Adventurous, optimistic, restless."
    if sign == "Capricorn":
        return "Disciplined, ambitious, serious."
    if sign == "Aquarius":
        return "Innovative, independent, unique."
    return "Empathetic, dreamy, sometimes escapist."

def answer_question(question, sign, lpn):
    q = question.lower()
    if "job" in q or "career" in q:
        return f"As a {sign}, focus on discipline. Life path {lpn} means steady efforts will work."
    if "love" in q or "marriage" in q:
        return f"{sign} energy suggests being honest in love. With life path {lpn}, patience is key."
    if "health" in q:
        return f"Your sign {sign} needs balance. {lpn} reminds you to keep routine healthy habits."
    return f"As a {sign}, trust your instincts. With life path {lpn}, keep consistent."
