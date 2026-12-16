import unittest
from bootstrap import ROOT,load,Lua51,LuaJIT
class EnhancedCompatibility(unittest.TestCase):
 def test_range_refreshes_every_panel_and_clears_missing_target(self):
  for engine in [Lua51,LuaJIT]:
   with self.subTest(engine=engine):
    v=load(engine);v.execute("""
     EE={ColorizeSettingName=function(_,v)return v end};local original=E.GetModule
     function E:GetModule(name)if name=='ElvUI_Enhanced'then return EE else return original(self,name)end end
     function DT:RegisterDatatext(name,category,events,onEvent,onUpdate,onClick,onEnter,onLeave,locale,extra,apply)Range={event=onEvent,update=onUpdate,apply=apply}end
     local LRC={GetRange=function()return minimum,maximum end};LibStub=function()return LRC end
     strjoin=string.join or function(separator,...)return table.concat({...},separator)end
     minimum,maximum=10,20;targetExists=true;function UnitExists()return targetExists end
    """)
    v.execute((ROOT/'ElvUI_Enhanced/Modules/Datatexts/Range.lua').read_text('utf-8-sig'))
    v.execute("""
     E.global.datatexts.settings['Target Range']=M.copy(G.datatexts.settings['Target Range'])
     local a={name='Target Range',text=UIParent:CreateFontString()};local b={name='Target Range',text=UIParent:CreateFontString()}
     for _,panel in ipairs({a,b})do Range.apply(panel,'|cffffffff');Range.update(panel,1)end
     assert(a.text:GetText():find('10',1,true)and a.text:GetText()==b.text:GetText())
     minimum,maximum=30,40;Range.update(a,1);Range.update(b,1);assert(a.text:GetText():find('30',1,true)and a.text:GetText()==b.text:GetText())
     targetExists=false;Range.event(a);Range.event(b);assert(a.text:GetText()==''and b.text:GetText()=='')
     targetExists=true;Range.event(a);Range.event(b);Range.update(a,1);Range.update(b,1);assert(a.text:GetText()==b.text:GetText()and a.text:GetText()~='')
    """)
 def test_progression_defaults_select_actual_wotlk_tiers(self):
  for engine in [Lua51,LuaJIT]:
   with self.subTest(engine=engine):
    v=load(engine);v.execute((ROOT/'ElvUI_Enhanced/Settings/Profile.lua').read_text('utf-8-sig'))
    v.execute("local t=P.enhanced.tooltip.progressInfo.tiers;assert(t.RS and t.ICC and t.ToC and t.Ulduar and not t.DS and not t.BWD)")
if __name__=='__main__':unittest.main()
