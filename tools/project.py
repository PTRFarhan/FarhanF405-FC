import json
def pro(name,classes,patterns):
    def nc(n,c,t,vd,vh): return dict(name=n,clearance=c,track_width=t,via_diameter=vd,via_drill=vh,bus_width=12,wire_width=6,
      diff_pair_gap=.25,diff_pair_width=.2,diff_pair_via_gap=.25,line_style=0,microvia_diameter=.3,microvia_drill=.1,
      pcb_color='rgba(0, 0, 0, 0.000)',schematic_color='rgba(0, 0, 0, 0.000)')
    return json.dumps({"board":{"design_settings":{"rules":{"min_clearance":0.2,"min_copper_edge_clearance":0.3,"min_hole_clearance":0.25,"min_hole_to_hole":0.25,
      "min_through_hole_diameter":0.3,"min_track_width":0.2,"min_via_annular_width":0.13,"min_via_diameter":0.5,"min_text_height":0.8,"min_text_thickness":0.08,"min_silk_clearance":0.0,"solder_mask_clearance":0.0},
      "rule_severities":{"lib_footprint_issues":"ignore","lib_footprint_mismatch":"ignore","courtyards_overlap":"ignore","silk_overlap":"ignore","starved_thermal":"warning","silk_over_copper":"ignore","silk_edge_clearance":"ignore"}}},
      "meta":{"filename":f"{name}.kicad_pro","version":1},
      "net_settings":{"classes":[nc(*c) for c in classes],"meta":{"version":3},"net_colors":None,"netclass_assignments":None,
        "netclass_patterns":[{"netclass":c,"pattern":p} for p,c in patterns]},
      "schematic":{"meta":{"version":1}},"sheets":[],"text_variables":{}},indent=2)
MAINC=[('Default',.2,.25,.6,.3),('P5V',.2,.6,.8,.4),('P3V3',.2,.35,.6,.3),('VX',.2,.8,.8,.4),('GND',.2,.3,.6,.3)]
MAINP=[('+5V','P5V'),('+3V3','P3V3'),('VSERVO','VX'),('VX_LINK','VX'),('GND','GND')]
POWC=[('Default',.2,.4,.7,.35),('BEC',.3,2.5,1.0,.5)]
POWP=[('+5V','BEC'),('BEC_5V','BEC'),('VX_LINK','BEC'),('VBAT','BEC')]
FPT='(fp_lib_table (version 7)\n (lib (name "FarhanFC")(type "KiCad")(uri "${KIPRJMOD}/../pustaka/FarhanFC.pretty")(options "")(descr "Modul FC custom"))\n)\n'
SYT='(sym_lib_table (version 7)\n (lib (name "FarhanFC")(type "KiCad")(uri "${KIPRJMOD}/../pustaka/FarhanFC.kicad_sym")(options "")(descr "Modul FC custom"))\n)\n'
