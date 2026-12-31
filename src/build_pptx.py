"""SciLab-inspired native, editable PowerPoint renderer (16:9)."""
from pathlib import Path
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_MARKER_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

W, H = 13.333333, 7.5
LABELS = {
    "cover":"Lesson", "starter":"Starter", "learning_objectives":"Learning objective",
    "success_criteria":"Success criteria", "new_knowledge":"New knowledge",
    "scaffolding":"Scaffolded explanation", "activity":"Student activity",
    "differentiation":"Differentiation", "check_understanding":"Check understanding",
    "plenary":"Exit ticket"
}


class Renderer:
    def __init__(self, profile):
        self.p = profile
        self.c = {k: RGBColor.from_string(v[1:].upper()) for k,v in profile["colors"].items()}
        self.r = Presentation()
        self.r.slide_width, self.r.slide_height = Inches(W), Inches(H)
        self.compact = profile["presentation_style"] == "scilab_compact"

    def box(self, slide, x,y,w,h, fill="surface", line=None, shape=MSO_SHAPE.RECTANGLE):
        s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill:
            s.fill.solid(); s.fill.fore_color.rgb = self.c[fill]
        else:
            s.fill.background()
        if line:
            s.line.color.rgb = self.c[line]; s.line.width = Pt(1)
        else:
            s.line.fill.background()
        return s

    def text(self, slide, text, x,y,w,h, size=24, color="text", display=False,
             bold=False, align=PP_ALIGN.LEFT, name=None):
        s = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        if name: s.name = name
        tf = s.text_frame
        tf.clear()
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
        tf.vertical_anchor = MSO_ANCHOR.TOP
        for i,line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.space_after = Pt(3)
            p.line_spacing = 1.04
            run = p.add_run(); run.text = line
            run.font.name = self.p["fonts"]["display" if display else "body"]
            run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = self.c[color]
        return s

    def rule(self, s,x,y,w, color="accent"):
        self.box(s,x,y,w,.025,color)

    def base(self, data, index, total, elapsed):
        s = self.r.slides.add_slide(self.r.slide_layouts[6])
        s.background.fill.solid(); s.background.fill.fore_color.rgb = self.c["background"]
        self.rule(s,.65,7.01,12.03,"secondary")
        self.text(s,self.p["school_name"],.65,7.12,4.8,.25,12,"muted")
        self.text(s,LABELS[data["section"]],5.37,7.12,3.6,.25,12,"muted",align=PP_ALIGN.CENTER)
        self.text(s,f"{data['minutes']} min  /  {elapsed}–{elapsed+data['minutes']} min",9.1,7.12,3.58,.25,12,"muted",align=PP_ALIGN.RIGHT)
        self.text(s,f"{index:02d} / {total:02d}     {LABELS[data['section']].upper()}",.68,.37,11.9,.30,13,"accent",bold=True)
        if data["type"] not in ("title","divider"):
            self.text(s,data["title"],.65,.85,12.0,1.23,32 if len(data["title"])>48 else 38,display=True,name="Title")
            self.rule(s,.67,2.12,12)
        return s

    def numbered_rows(self,s,items,x=.72,y=3.0,w=11.9,h=3.62):
        spacing=h/len(items)
        for i,item in enumerate(items):
            cy=y+i*spacing
            self.text(s,f"{i+1:02d}",x,cy,.65,.43,18,"accent",bold=True)
            self.text(s,item,x+.85,cy,w-.85,spacing-.13,22 if len(items)>3 else 25)
            if i<len(items)-1:self.rule(s,x+.85,cy+spacing-.09,w-.85,"secondary")

    def render_title(self,s,d,plan):
        self.box(s,9.25,.98,3.42,5.60,"surface")
        # Abstract aperture: native geometry, no topic-specific stock art.
        for offset in (0,.34,.68):
            self.box(s,9.65+offset,2.12+offset,2.62-2*offset,2.62-2*offset,
                     None,"accent" if offset==.68 else "secondary",MSO_SHAPE.OVAL)
        self.box(s,10.88,3.35,.16,.16,"accent",shape=MSO_SHAPE.OVAL)
        self.text(s,plan["subject"].upper()+"  /  "+plan["year_group"].upper(),.69,1.48,8.2,.45,18,"accent",bold=True)
        self.text(s,d["title"],.65,2.03,8.15,2.48,45 if len(d["title"])>48 else 56,display=True,name="Title")
        self.rule(s,.69,4.75,2.0)
        self.text(s,d["subtitle"],.69,5.03,8.1,1.45,24,"muted",name="Subtitle")

    def render_divider(self,s,d,plan):
        self.box(s,.66,1.35,.12,4.9,"accent")
        self.text(s,d["title"],1.17,2.07,11.0,2.1,52 if len(d["title"])<48 else 44,display=True,name="Title")
        self.text(s,d["subtitle"],1.2,4.55,10.7,1.6,26,"muted")

    def render_content(self,s,d,plan):
        self.text(s,d["lead"],.73,2.35,11.85,.83,24,"muted",display=True)
        self.numbered_rows(s,d["points"],y=3.32,h=3.43)

    def render_criteria(self,s,d,plan):
        criteria=plan["success_criteria"]
        pitch=4.3/len(criteria)
        for i,c in enumerate(criteria):
            y=2.38+i*pitch
            self.box(s,.72,y,1.05,pitch-.18,"secondary")
            self.text(s,c["id"],.81,y+.16,.85,.42,22,"text",bold=True,align=PP_ALIGN.CENTER)
            self.text(s,c["text"],2.02,y+.12,10.3,pitch-.23,25 if len(criteria)<4 else 22)
            self.rule(s,2.02,y+pitch-.12,10.45,"secondary")

    def render_diagram(self,s,d,plan):
        self.text(s,d["lead"],.72,2.34,11.9,.85,23,"muted")
        n=len(d["steps"]); gap=.42; width=(11.9-gap*(n-1))/n
        for i,step in enumerate(d["steps"]):
            x=.72+i*(width+gap)
            self.box(s,x,3.27,width,2.50,"surface")
            self.rule(s,x,3.27,width)
            self.text(s,step["label"],x+.16,3.45,width-.32,.76,23 if n<=3 else 19,"accent",display=True)
            self.text(s,step["detail"],x+.16,4.30,width-.32,1.33,19 if n<=3 else 17)
            if i<n-1:self.box(s,x+width+.065,4.28,.28,.28,"accent",shape=MSO_SHAPE.RIGHT_ARROW)
        self.text(s,d["takeaway"],.72,6.02,11.9,.76,22)

    def render_chart(self,s,d,plan):
        c=d["chart"]
        # White chart plot for reliable axis contrast across PowerPoint versions.
        chart_data=CategoryChartData(); chart_data.categories=c["categories"]
        for series in c["series"]:chart_data.add_series(series["name"],series["values"])
        kind=XL_CHART_TYPE.LINE_MARKERS if c["kind"]=="line" else XL_CHART_TYPE.COLUMN_CLUSTERED
        panel=self.box(s,.72,2.38,8.0,3.99, None)
        panel.fill.solid();panel.fill.fore_color.rgb=RGBColor.from_string("F5F2EB")
        chart=s.shapes.add_chart(kind, Inches(.72), Inches(2.38), Inches(8.0), Inches(3.99), chart_data).chart
        chart.has_legend=False;chart.has_title=False
        chart.chart_style=10
        for axis,label in [(chart.category_axis,c["x_label"]),(chart.value_axis,c["y_label"])]:
            axis.has_title=True; axis.axis_title.text_frame.text=label
            for p in axis.axis_title.text_frame.paragraphs:
                for r in p.runs:r.font.name=self.p["fonts"]["body"];r.font.size=Pt(13);r.font.color.rgb=RGBColor.from_string("09121E")
            axis.tick_labels.font.name=self.p["fonts"]["body"];axis.tick_labels.font.size=Pt(12);axis.tick_labels.font.color.rgb=RGBColor.from_string("09121E")
        if min(c["series"][0]["values"])>=0: chart.value_axis.minimum_scale=0
        for ser in chart.series:
            if c["kind"]=="line":
                ser.format.line.color.rgb=self.c["secondary"];ser.format.line.width=Pt(3)
                ser.marker.style=XL_MARKER_STYLE.CIRCLE;ser.marker.size=8
                ser.marker.format.fill.solid();ser.marker.format.fill.fore_color.rgb=self.c["accent"]
                ser.marker.format.line.color.rgb=self.c["secondary"]
            else:
                ser.format.fill.solid();ser.format.fill.fore_color.rgb=self.c["secondary"]
        # Put source into embedded Edit Data workbook, outside plotted ranges.
        from io import BytesIO
        from zipfile import ZipFile, ZIP_DEFLATED
        workbook=chart.part.chart_workbook.xlsx_part
        row_number=len(c["categories"])+3
        result=BytesIO()
        with ZipFile(BytesIO(workbook.blob)) as original, ZipFile(result,"w",ZIP_DEFLATED) as output:
            for item in original.infolist():
                raw=original.read(item.filename)
                if item.filename=="xl/worksheets/sheet1.xml":
                    # Preserve original namespace declarations and extension prefixes.
                    import html
                    insert=f'<row r="{row_number}"><c r="A{row_number}" t="inlineStr"><is><t>{html.escape("Source: "+c["source"])}</t></is></c></row>'
                    raw=raw.replace(b"</sheetData>",insert.encode()+b"</sheetData>")
                    import re
                    raw=re.sub(rb'<dimension ref="([^"]+)"',lambda m: b'<dimension ref="'+m.group(1).split(b":")[0]+b":B"+str(row_number).encode()+b'"',raw, count=1)
                output.writestr(item,raw)
        workbook.blob=result.getvalue()
        self.text(s,c["source"],.72,6.46,8.0,.40,12,"muted")
        self.text(s,d["question"],9.0,2.48,3.55,1.63,23,display=True)
        y=4.25
        for prompt in d["prompts"]:
            self.text(s,"• "+prompt,9.0,y,3.52,.77,18,"muted");y+=.84

    def render_activity(self,s,d,plan):
        self.text(s,d["instruction"],.72,2.34,11.9,.78,24,"accent",display=True)
        self.numbered_rows(s,d["steps"],y=3.24,h=2.68)
        self.box(s,.72,6.04,11.9,.68,"secondary")
        self.text(s,"Submit: "+d["deliverable"],.91,6.15,11.50,.48,19)

    def render_tiers(self,s,d,plan):
        self.text(s,d["shared_goal"],.72,2.35,11.9,.83,23,"muted")
        for i,t in enumerate(d["tiers"]):
            x=.72+i*4.04
            self.box(s,x,3.23,3.83,3.46,"surface" if i!=1 else "secondary")
            self.rule(s,x,3.23,3.83)
            self.text(s,t["name"],x+.17,3.41,3.49,.46,27,"accent",display=True)
            self.text(s,t["task"],x+.17,4.02,3.49,1.38,18)
            self.text(s,"SCAFFOLD",x+.17,5.47,3.49,.28,12,"accent",bold=True)
            self.text(s,t["scaffold"],x+.17,5.77,3.49,.81,16)

    def render_hinge(self,s,d,plan):
        self.text(s,d["question"],.72,2.34,11.9,1.0,27,display=True)
        for i,o in enumerate(d["options"]):
            x=.72+(i%2)*6.05;y=3.46+(i//2)*1.57
            self.box(s,x,y,5.84,1.36,"surface",line="secondary")
            self.text(s,o["id"],x+.19,y+.17,.55,.65,30,"accent",display=True)
            self.text(s,o["text"],x+.91,y+.17,4.72,1.07,22)
        self.text(s,"Choose independently. Be ready to explain your choice.",.72,6.67,11.9,.29,14,"muted")

    def render_exit(self,s,d,plan):
        self.box(s,.72,2.35,.12,4.30,"accent")
        self.text(s,d["instruction"],1.03,2.35,11.45,.53,23,"accent")
        n=len(d["questions"]); pitch=3.78/n
        for i,q in enumerate(d["questions"]):
            y=3.02+i*pitch
            self.text(s," / ".join(q["criterion_ids"]),1.03,y,1.85,pitch-.08,16,"accent",bold=True)
            self.text(s,q["question"],2.95,y,9.48,pitch-.09,23 if n<=3 else 20)
            if i<n-1:self.rule(s,2.95,y+pitch-.08,9.47,"secondary")

    def add(self,d,plan,i,elapsed):
        s=self.base(d,i,len(plan["slides"]),elapsed)
        getattr(self,"render_"+d["type"])(s,d,plan)
        notes=d["notes"]
        if d["type"]=="hinge":
            notes+="\n\nANSWER: "+d["correct"]+"\nMisconception map:\n"+"\n".join(
                f"{o['id']}: {o['misconception']}" for o in d["options"] if o["misconception"])
            notes+="\nTeacher response: "+d["teacher_guidance"]
        elif d["type"]=="exit":
            notes+="\n\nMarking guide:\n"+"\n".join(
                f"{', '.join(q['criterion_ids'])}: {q['answer']}" for q in d["questions"])
        elif d["type"]=="chart":
            notes+="\n\nData source: "+d["chart"]["source"]+"\nVerify data and units before teaching."
        s.notes_slide.notes_text_frame.text=notes
        return s


def build(plan, profile, output):
    from .generate import validate_plan, validate_profile
    validate_plan(plan); validate_profile(profile)
    renderer=Renderer(profile)
    if renderer.compact:
        # Compact style uses the same slide types with slightly smaller text.
        original=renderer.text
        def compact(slide,text,x,y,w,h,size=24,*args,**kwargs):
            return original(slide,text,x,y,w,h,max(12,size-2),*args,**kwargs)
        renderer.text=compact
    elapsed=0
    for i,d in enumerate(plan["slides"],1):
        renderer.add(d,plan,i,elapsed)
        elapsed+=d["minutes"]
    output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
    renderer.r.save(output)
    return output
