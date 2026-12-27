// peek.c：偷窺伎倆。NEW
// 設計：docs/PEEK.md（依舊站 peek 重製）
//   盜賊專用。看出同一處的玩家或 NPC 身上帶了哪些東西，不限穿戴中的。

#include <ansi.h>

inherit F_CLEAN_UP;

#define PEEK_SKILL   "peek"
#define HELP_FILE    "/docs/help/peek.txt"

void create() { seteuid(getuid()); }

// 每次增加的疲勞：手法生疏時 3，熟練後 2，老練後 1。
int fatigue_cost(int skill)
{
    if( skill >= 100 ) return 1;
    if( skill >= 40 ) return 2;
    return 3;
}

// 比照偷襲暗算靠近時的判定：3 × (機敏 + 偷窺伎倆) 對上 警覺 + random(精)。
// 對方昏迷不醒時一定看得到。
int see_through(object me, object victim)
{
    if( !living(victim) ) return 1;
    return 3 * (me->query_attr("dex") + me->query_skill(PEEK_SKILL))
        >= victim->query_ability("awarness") + random(victim->query_stat("gin"));
}

// 只有對清醒的活人下手才算歷練；昏迷的人與練武用的假人學不到東西。
int worth_learning(object victim)
{
    return living(victim) && !victim->query("training_dummy") && !victim->query("TARGET_STAKE");
}

string item_line(object ob) { return "　" + ob->short(); }

int main(object me, string arg)
{
    object victim, *inv;
    int learn;

    if( me->query_class() != "thief" && !wizardp(me) )
        return notify_fail("你不是盜賊，不懂得這種窺探他人行囊的門道。\n");
    if( me->query("life_form") == "ghost" )
        return notify_fail("人死了就一了百了，快去找城隍復活吧！\n");
    if( me->query_temp("block_msg/vision") )
        return notify_fail("你現在什麼也看不到！\n");
    if( me->is_busy() )
        return notify_fail("你現在沒有空！\n");
    if( !arg || arg == "" )
        return notify_fail("指令格式：peek <人物>\n");

    victim = present(arg, environment(me));
    if( !victim || !victim->is_character() || victim->is_corpse() || !victim->visible(me) )
        return notify_fail("你想窺探的對象不在這裡。\n");
    if( victim == me )
        return notify_fail("你自己身上有什麼東西，難道還要偷看？\n");
    if( wizardp(victim) && !wizardp(me) )
        return notify_fail("對方身上彷彿籠著一層雲霧，你什麼也瞧不出來。\n");
    if( me->query_stat("fatigue") >= me->query_stat_maximum("fatigue") )
        return notify_fail("你累得兩眼發花，實在沒有精神再去窺探別人。\n");

    me->supplement_stat("fatigue", fatigue_cost(me->query_skill(PEEK_SKILL)));
    me->start_busy(1);
    learn = worth_learning(victim);

    if( !see_through(me, victim) ) {
        tell_object(me, "你偷偷打量了" + victim->name() + "半天，還是瞧不出"
            + gender_pronoun(victim) + "身上藏了些什麼。\n");
        tell_object(victim, me->name() + "賊溜溜的目光在你身上轉來轉去，不知道在打什麼主意。\n");
        if( learn ) me->improve_skill(PEEK_SKILL, random(me->query_attr("cor")) + 1);
        return 1;
    }

    inv = all_inventory(victim);
    if( !sizeof(inv) )
        tell_object(me, "你經過一番觀察，發現" + victim->name() + "身上什麼也沒帶。\n");
    else
        me->start_more_if_needed("你經過一番觀察，發現" + victim->name() + "身上攜帶這些東西：\n"
            + implode(map_array(inv, (: item_line :)), "\n") + "\n");

    if( learn ) {
        me->improve_skill(PEEK_SKILL, COMBAT_D->int_formula_exp(me));
        // 舊站規則：每次得到膽識 ÷ 3 的偷窺能力，裝備提升的膽識不算。
        me->gain_score("peek ability", me->query_attr("cor", 1) / 3);
    }
    return 1;
}

// help peek 會先找到這個指令，所以直接顯示技能說明檔，內容只維護一份。
int help(object me)
{
    me->start_more_if_needed(read_file(HELP_FILE));
    return 1;
}
