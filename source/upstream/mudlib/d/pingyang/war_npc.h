// /d/pingyang/war_npc.h — 「平陽密函」事件的 NPC 掛鉤（docs/AREA_PINGYANG.md）。
//
// 會參戰的 NPC（平陽寨、武威軍營）在檔頭 include 這個檔：
//   1. create() 裡 setup() 之前呼叫 PINGYANG_WAR_BOOST：事件要生出提升過的分身時，
//      由事件程式改等級、強度與戰法；平常什麼都不做。
//   2. 被打昏、或比試落敗（NPC 之間用 fight，勝負一分就收招）時先問事件程式：
//      NPC 之間只打暈不打死，敗給別的 NPC 就出局（離場）。
#include "/d/pingyang/pingyang.h"

#define PINGYANG_WAR_BOOST  PINGYANG_WAR_D->boost_me(this_object())

varargs void unconcious(string reason)
{
    if( PINGYANG_WAR_D->on_knockout(this_object()) ) return;
    ::unconcious(reason);
}

void lose_fight(object opponent)
{
    if( PINGYANG_WAR_D->on_knockout(this_object()) ) return;
    ::lose_fight(opponent);
}

void die()
{
    PINGYANG_WAR_D->on_death(this_object());
    ::die();
}
