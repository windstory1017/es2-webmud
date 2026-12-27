inherit F_CLEAN_UP;

int main(object me, string str)
{
    object ob;
    int fatigue;

    seteuid(ROOT_UID);
    if(!str) return notify_fail("指令格式: heal <使用者>\n");

    ob = present(str, environment(me));
    if( !ob ) ob = LOGIN_D->find_body(str);
    if( !ob ) ob = me;

    ob->heal_stat("gin", 9999);
    ob->heal_stat("kee", 9999);
    ob->heal_stat("sen", 9999);
    ob->heal_stat("HP", 9999);

    ob->supplement_stat("gin", 9999);
    ob->supplement_stat("kee", 9999);
    ob->supplement_stat("sen", 9999);
    ob->supplement_stat("HP", 9999);

    // 疲勞降 100（最低到 0）；沒有疲勞這項數值的 NPC 不處理。
    if( ob->query_stat_maximum("fatigue") > 0 ) {
        fatigue = ob->query_stat("fatigue") - 100;
        ob->set_stat_current("fatigue", fatigue < 0 ? 0 : fatigue);
    }

    // ok ..
    message_vision("$N用巫師的神力治療$n的傷勢。\n", me, ob);
    return 1;
}

int help(object me)
{
write(@HELP
指令格式 : heal <某人>

此指令可讓你(妳)將某人的精、氣、神、形體完全恢復，並降低疲勞 100。
HELP
    );
    return 1;
}

