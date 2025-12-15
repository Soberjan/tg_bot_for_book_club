import sqlite3
import os

from PIL import Image, ImageDraw, ImageFont
import textwrap

db_address = "/home/niger/tg_bot/database.db"
achievements_address = '/home/niger/tg_bot/achievements/'

def create_achievement(picture, title_text, description_text):
    background = Image.open("UIElements/main_background.png")

    picture = picture.resize((700, 700))
    picture_pos = (200, 200)
    background.paste(picture, picture_pos)

    frame = Image.open("UIElements/frame.png")
    background = Image.alpha_composite(background, frame)


    title_font = ImageFont.truetype("UIElements/americanhorrorstory.otf", 90)
    description_font = ImageFont.truetype("UIElements/americanhorrorstory.otf", 50)
    text_color = (212, 207, 197)

    draw = ImageDraw.Draw(background)

    wrapped_title = textwrap.wrap(title_text, 20)
    title_pos = (980, 156)
    draw.text(title_pos, wrapped_title[0], font=title_font, fill=text_color)
    if len(wrapped_title) > 1:
        title_pos = (990, 280)
        draw.text(title_pos, wrapped_title[1], font=title_font, fill=text_color)

    wrapped_description = textwrap.wrap(description_text, 34)

    y = 410
    for text in wrapped_description:
        description_pos = (1020, y)
        draw.text(description_pos, text, font=description_font, fill=text_color)
        y += 60
    
    texture_background = Image.open("UIElements/paper_texture.png")
    texture_background.putalpha(25)
    background = Image.alpha_composite(background, texture_background)

    stump = Image.open("UIElements/stump.png")
    background = Image.alpha_composite(background, stump)

    achievement_id = len(os.listdir('achievements'))
    background.save(achievements_address + f'{achievement_id}.png')
    return achievement_id

def give_achievement(user_id, giver_id, title_str, description_str, picture):
    last_achievement_id = create_achievement(picture, title_str, description_str)
    achievement_path = achievements_address + f'{last_achievement_id}.png'

    con = sqlite3.connect(db_address)
    cur = con.cursor()
    cur.execute("INSERT INTO achievements VALUES(?, ?, ?)", (str(user_id), achievement_path, str(giver_id)))
    con.commit()
    con.close()

    return 'Ачивка успешно выдана :)'

def get_user_achievements(user_id):
    con = sqlite3.connect(db_address)
    cur = con.cursor()
    
    res = cur.execute("SELECT path, rowid FROM achievements WHERE user_id=?", (str(user_id),)).fetchall()
    con.close()
    # ####################################################
    # # НЕ ЗАБЫТЬ УБРАТЬ!!!!!!!!!!!!!!!!!!!!!!!
    # res = [list(r) for r in res]
    # for i in range(len(res)):
    #     res[i][0] = res[i][0].replace('niger', 'soberjan/PythonProjects/tg_bot')
    # # print(res)
    # # print()
    # ####################################################
    return res

def get_achievement_giver_id(achievement_id):
    con = sqlite3.connect(db_address)
    cur = con.cursor()
    
    res = cur.execute("SELECT giver_id FROM achievements WHERE rowid=?", (achievement_id,)).fetchone()
    con.close()
    return res[0]
    
def delete_achievement(achievement_id):
    con = sqlite3.connect(db_address)
    cur = con.cursor()
    
    cur.execute('DELETE FROM achievements WHERE rowid=?', (achievement_id,))
    con.commit()
    con.close()
    return 'ачивка успешно удалена'
    
    

if __name__ == '__main__':
    pass