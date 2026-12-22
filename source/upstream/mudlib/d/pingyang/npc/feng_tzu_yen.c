// /d/pingyang/npc/feng_tzu_yen.c — 平陽寨軍師 封子硯（軍議堂常駐）。
// 原是軍中參軍，沙盤是他捏的。書生，不主動攻擊。

#include <npc.h>
inherit F_FIGHTER;
inherit F_BANDIT;   // 土匪檔：殺死的軍人得到戰場功勳（不主動攻擊，見下方 attitude）
#include "/d/pingyang/war_npc.h"

void create()
{
    seteuid(getuid());
    set_name("封子硯", ({ "feng tzu-yen", "feng", "tzu-yen" }));
    set("title", "平陽寨軍師");
    set_race("human");
    set_class("scholar");
    set_level(60);
    set("gender", "male");
    set("age", 41);
    set("attitude", "peaceful");
    set("long", "封子硯一身洗得發白的青衫，袖口沾著幾點墨跡，說話不急不徐。他原是軍中的參軍，寫得一手好字，堂中那座沙盤便是他一把土一把土捏出來的。\n");
    set("chat_chance", 2);
    set("chat_msg", ({
        (: command, "emote 拈起一面小旗，在沙盤上挪了半寸，又輕輕插了回去。" :),
        (: command, "say 寨裡的弟兄當年替朝廷賣命，換來的是什麼？被人當成棄子，扔在陣前等死罷了。" :),
    }));
    set_power("A");
    PINGYANG_WAR_BOOST;
    setup();
    carry_object("/obj/area/obj/robe")->wear();
    carry_object("/obj/area/obj/pen")->wield();
}
