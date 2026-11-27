import os,json,html
from data import FEAT,MORE,CO,SEC
B="https://moeedd.github.io"
EM="moeediqbal0314@gmail.com";PH="+92 314 220 9201";TEL="+923142209201"
LI="https://www.linkedin.com/in/mmoeediqbal";UP="https://www.upwork.com/freelancers/~01407836f3ee1fcc49";GH="https://github.com/Moeedd"
ALL=FEAT+MORE
def e(x):return html.escape(x,quote=True)
def dom(u):return u.split("/")[0]
NAV=[("About","about.html"),("Work","portfolio.html"),("Companies","companies.html"),("Contact","index.html#contact")]
PERSON={"@type":"Person","@id":B+"/#moeed","name":"Moeed Iqbal","alternateName":["Muhammad Moeed","Moeedd"],"url":B+"/","jobTitle":"Senior CMS & Automation Developer",
 "description":"Moeed Iqbal is a Senior CMS and Automation Developer based in Karachi, Pakistan. He builds websites on WordPress, WooCommerce, Shopify, Webflow and GoHighLevel, and automates lead generation with n8n.",
 "email":"mailto:"+EM,"telephone":PH,"address":{"@type":"PostalAddress","addressLocality":"Karachi","addressRegion":"Sindh","addressCountry":"PK"},
 "worksFor":{"@type":"Organization","name":"Inovixa Tech Pvt Ltd"},"sameAs":[LI,UP,GH],
 "knowsAbout":["WordPress","WooCommerce","Elementor","Shopify","Liquid","Webflow","GoHighLevel","n8n","AI automation","Lead generation","SEO","Figma","UI/UX design","Hostinger","cPanel","Web development","CMS development"]}
FAQ=[("Who is Moeed Iqbal?","Moeed Iqbal (also written Muhammad Moeed, GitHub username Moeedd) is a Senior CMS and Automation Developer based in Karachi, Pakistan. He builds websites on WordPress, WooCommerce, Shopify, Webflow and GoHighLevel, and sets up the automations behind them."),
("What does Moeed Iqbal do?","He designs and builds websites and online stores, works on both the front end and the back end of a CMS, builds GoHighLevel funnels, forms, pipelines and automations, scrapes and follows up leads with AI automation and n8n, and handles SEO and speed work."),
("Where does Moeed Iqbal work?","He is currently Senior CMS Developer at Inovixa Tech in Karachi. Before that he worked with 7Roars, Legendesk, United Global Solutions, 95 Solutions, Agency 365, Rightmedia Marketing, Techrify and DigitEMB."),
("Which countries does he work with?","Clients in the United Kingdom, United States, Australia, the UAE and Germany, as well as Pakistan."),
("How can I hire Moeed Iqbal?","Message him on Upwork or LinkedIn, or email "+EM+" or WhatsApp "+PH+". He also takes projects from Fiverr clients and can work from documentation or Figma files."),
("What are his strongest skills?","WordPress, WooCommerce, Elementor, Shopify (Liquid), Webflow, GoHighLevel, n8n automation, Figma UI/UX at a mid level, SEO at a mid level, and Hostinger and cPanel server management.")]
def page(path,title,desc,body,p="",cur="",extra=None):
    url=B+"/"+("" if path=="index.html" else path)
    nav="".join('<a href="%s%s">%s</a>'%(p,h,t) for t,h in NAV)
    g=[{"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"isPartOf":{"@id":B+"/#site"},"about":{"@id":PERSON["@id"]}},
       {"@type":"WebSite","@id":B+"/#site","url":B+"/","name":"Moeed Iqbal","publisher":{"@id":PERSON["@id"]}}]
    g.append(PERSON if path=="index.html" else {"@id":PERSON["@id"]})
    if path=="index.html":
        g[0]["@type"]="ProfilePage";g[0]["mainEntity"]={"@id":PERSON["@id"]}
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})
    if extra:g+=extra
    ld=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
    return '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><meta name="author" content="Moeed Iqbal"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="%s"><meta name="theme-color" content="#0E0E0C">
<meta property="og:type" content="%s"><meta property="og:site_name" content="Moeed Iqbal"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s">
<link rel="alternate" type="text/plain" href="%s/llms.txt" title="llms.txt"><link rel="me" href="%s"><link rel="me" href="%s"><link rel="me" href="%s">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700;9..40,800&family=DM+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%sstyle.css">
<script>var h=document.documentElement;h.className+=" js";if(document.referrer.indexOf(location.host)>-1&&location.host){h.className+=" cover";setTimeout(function(){h.className=h.className.replace(" cover","")},2600)}</script>
<script type="application/ld+json">%s</script></head><body>
<div id="pg"></div><div class="ring"><span></span></div><div class="dot"></div><div class="pt"></div>
<nav><div class="wrap"><b><a href="%sindex.html">Moeed Iqbal</a></b><div>%s</div></div></nav>
<main>%s</main>
<footer><div class="wrap"><div>Moeed Iqbal<br>Senior CMS &amp; Automation Developer, Karachi, Pakistan</div>
<div><a rel="me noopener" href="%s">LinkedIn</a> &nbsp; <a rel="me noopener" href="%s">GitHub</a> &nbsp; <a rel="me noopener" href="%s">Upwork</a><br><a href="mailto:%s">%s</a> &nbsp; <a href="tel:%s">%s</a></div></div></footer>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script><script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script><script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script><script src="%sapp.js"></script></body></html>'''%(e(title),e(desc),url,"profile" if path=="index.html" else "website",e(title),e(desc),url,e(title),e(desc),B,LI,UP,GH,p,ld,p,nav,body,LI,GH,UP,EM,EM,TEL,PH,p)
def w(path,s):
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True);open(path,"w",encoding="utf-8").write(s)
def sh(lab,h):return '<h2 data-chars>%s</h2>'%h
def card(u,sub=""):
    d=dom(u);return '<a class="site fu" href="https://%s" target="_blank" rel="noopener" data-cursor="Visit"><div class="art" data-d="%s"></div><div class="mt"><div>%s<em>%s</em></div><span>↗</span></div></a>'%(u,d,d,sub)
def sites(lst,cls="sites",sub=""):return '<div class="%s">'%cls+"".join(card(u,sub) for u in lst)+'</div>'
def cos(p=""):return '<div class="cos">'+"".join('<a class="co fu" href="%scase-studies/%s.html" data-cursor="Open"><small>%s%s</small><h3>%s</h3><p>%s</p><span>Read case study ↗</span></a>'%(p,c["s"],c["role"]," · "+c["tp"] if c["tp"] else "",c["n"],c["sum"]) for c in CO)+'</div>'
def exp():return '<div class="exp">'+"".join('<a class="fu" href="case-studies/%s.html" data-cursor="Open"><small>%02d</small><div><h3>%s</h3><p>%s</p></div>%s</a>'%(c["s"],i+1,c["n"],c["role"],'<span class="tp">%s</span>'%c["tp"] if c["tp"] else "<span></span>") for i,c in enumerate(CO))+'</div>'
def logo(c):return '<span class="lg" data-logo="logos/%s.png">%s</span>'%(c["s"],c["n"])
mar="".join(logo(c) for c in CO)
chips="".join('<a href="about.html#%s">%s</a>'%(d["id"],d["k"]) for d in SEC)
facts=[("Name","Moeed Iqbal (Muhammad Moeed, GitHub: Moeedd)"),("Role","Senior CMS &amp; Automation Developer"),("Based in","Karachi, Pakistan"),("Works with","UK, US, Australia, UAE, Germany"),("Platforms","WordPress, WooCommerce, Shopify, Webflow, GoHighLevel"),("Also","n8n, AI automation, SEO, Figma"),("Contact",'<a href="mailto:%s">%s</a>'%(EM,EM))]
home='''<header class="hero"><canvas id="net"></canvas><div class="wrap"><div>
<h1 class="name" data-chars>Moeed Iqbal</h1><p class="role" data-chars>Senior CMS and automation developer.</p>
<p class="lead fu">I build and fix websites on WordPress, Shopify, Webflow and GoHighLevel, and I wire up the automations behind them, for clients in the UK, US, Australia, UAE and Germany.</p>
<div class="row fu"><a class="btn mag" href="portfolio.html">View my work</a><a class="btn o mag" href="#contact">Get in touch</a></div>
<ul class="tags fu"><li>WordPress</li><li>WooCommerce</li><li>Shopify</li><li>Webflow</li><li>GoHighLevel</li><li>n8n</li><li>AI integrations</li></ul></div></div></header>
<div class="logos" aria-hidden="true"><small>Companies I have worked with</small><div class="in">%s%s</div></div>
<section><div class="wrap">%s%s%s<div class="more fu"><a class="btn o mag" href="portfolio.html">See all %d projects</a></div></div></section>
<section><div class="wrap">%s%s</div></section>
<section><div class="wrap">%s%s</div></section>
<section><div class="wrap">%s<div class="chips fu">%s</div></div></section>
<section><div class="wrap"><div class="two"><div>%s<dl class="facts fu">%s</dl></div><div>%s</div></div></div></section>
<section id="contact"><div class="wrap"><div class="dark"><h2 data-chars>Have a project in mind?</h2><a class="big fu" href="mailto:%s">%s</a><a class="big fu" href="tel:%s">%s</a><div class="row fu"><a class="btn mag" href="https://wa.me/%s" target="_blank" rel="noopener">WhatsApp</a><a class="btn o mag" href="%s" target="_blank" rel="noopener">LinkedIn</a><a class="btn o mag" href="%s" target="_blank" rel="noopener">Upwork</a></div></div></div></section>'''%(mar,mar,sh("","Selected work"),sites(FEAT[:2],"sites f","Featured"),sites(FEAT[2:]).replace('<div class="sites">','<div class="sites" style="margin-top:18px">'),len(ALL),sh("","Companies I have worked with"),exp(),sh("","Case studies"),cos(),sh("","What I do"),chips,sh("","Quick facts"),"".join("<div><dt>%s</dt><dd>%s</dd></div>"%f for f in facts),"".join("<details class='fu'><summary>%s</summary><p>%s</p></details>"%(e(q),e(a)) for q,a in FAQ),EM,EM,TEL,PH,TEL,LI,UP)
w("index.html",page("index.html","Moeed Iqbal | Senior CMS & Automation Developer, Karachi","Moeed Iqbal is a Senior CMS and Automation Developer in Karachi, Pakistan, building WordPress, Shopify, Webflow and GoHighLevel sites.",home))
w("portfolio.html",page("portfolio.html","Portfolio | Moeed Iqbal","Websites built or worked on by Moeed Iqbal: WordPress, WooCommerce, Shopify, Webflow and GoHighLevel projects.",'<header class="ph2"><div class="wrap"><h1 data-chars>Portfolio</h1><p class="lead fu">%d live websites I built or worked on. The best ones are first.</p></div></header><section><div class="wrap">%s<h2 data-chars style="margin:var(--sp) 0 clamp(36px,5vw,56px)">More projects</h2>%s</div></section>'%(len(ALL),sites(FEAT,"sites","Top"),sites(MORE)),"","portfolio.html"))
w("companies.html",page("companies.html","Companies | Moeed Iqbal","Companies Moeed Iqbal has worked with: Inovixa Tech, 7Roars, Legendesk, United Global Solutions, 95 Solutions, Agency 365, Rightmedia Marketing, Techrify and DigitEMB.",'<header class="ph2"><div class="wrap"><h1 data-chars>Companies</h1><p class="lead fu">Full-time, part-time and remote roles, each with a case study.</p></div></header><section><div class="wrap">%s</div></section>'%cos(),"","companies.html"))
def sec(i,d):
    r=""
    if d.get("term"):r+='<div class="term"><div class="bar"><i></i><i></i><i></i></div><div class="b">'+"".join("<p>%s</p>"%x for x in d["term"])+'</div></div>'
    if d.get("flow"):r+='<div class="flow">'+"<em>→</em>".join("<span>%s</span>"%x for x in d["flow"])+'</div>'
    r+="".join('<div class="co cd fu"><h3>%s</h3><p>%s</p></div>'%x for x in d["cards"])
    lv='<div class="lvl fu"><b>%s</b>%s</div>'%(d["lvl"][0],"".join('<i class="on"></i>' if j<d["lvl"][1] else "<i></i>" for j in range(5))) if d.get("lvl") else ""
    return '<section class="ab%s" id="%s"><div class="wrap g"><div class="l"><small class="k fu">%02d · %s</small><h2 data-chars>%s</h2><p class="lead fu">%s</p>%s</div><div class="r">%s</div></div></section>'%(" alt" if i%2 else "",d["id"],i+1,d["k"],d["t"],d["intro"],lv,r)
w("about.html",page("about.html","About Moeed Iqbal | Skills, Hosting, SEO, Shopify, GoHighLevel","About Moeed Iqbal: how he works with Upwork and Fiverr clients, server side, Figma, SEO, ads, AI automation, CMS, Shopify and GoHighLevel.",'<header class="ph2"><div class="wrap"><h1 data-chars>About me</h1></div></header>'+"".join(sec(i,d) for i,d in enumerate(SEC))+'<section><div class="wrap"><div class="row fu"><a class="btn mag" href="index.html#contact">Work with me</a><a class="btn o mag" href="portfolio.html">See my work</a></div></div></section>',"","about.html"))
for i,c in enumerate(CO):
    nx=CO[(i+1)%len(CO)]
    pr=sites(c["proj"],"sites f") if c["proj"] else '<p>Projects from this role are in the <a href="../portfolio.html"><u>portfolio</u></a>.</p>'
    b='''<header class="ph2"><div class="wrap"><p class="lead fu">Case study</p><h1 data-chars>%s</h1><p class="lead fu">%s</p>
<div class="glance fu"><div><small>Role</small><b>%s</b></div><div><small>Company</small><b>%s</b></div><div><small>Platforms</small><b>%s</b></div><div><small>Type</small><b>%s</b></div></div></div></header>
<section><div class="wrap" style="padding-top:0"><div class="cs fu"><h3>The brief</h3><p>%s</p></div><div class="cs fu"><h3>What I did</h3><ul>%s</ul></div><div class="cs fu"><h3>How I worked</h3><p>%s</p></div><div class="cs fu"><h3>Result</h3><p>%s</p></div><div class="cs fu"><h3>Stack</h3><ul class="tags">%s</ul></div><div class="cs fu"><h3>Projects</h3><div>%s</div></div>
<a class="nx fu" href="%s.html" data-cursor="Next"><small>Next case study</small>%s</a></div></section>'''%(c["n"],c["role"],c["role"],c["n"],", ".join(c["stack"][:2]),c["tp"] or "-",c["brief"],"".join("<li>%s</li>"%x for x in c["did"]),c["how"],c["res"],"".join("<li>%s</li>"%x for x in c["stack"]),pr,nx["s"],nx["n"])
    w("case-studies/%s.html"%c["s"],page("case-studies/%s.html"%c["s"],"%s case study | Moeed Iqbal"%c["n"],"Moeed Iqbal worked as %s at %s. %s"%(c["role"],c["n"],c["sum"]),b,"../"))
w("404.html",page("404.html","Page not found | Moeed Iqbal","Page not found.",'<header class="ph2"><div class="wrap"><h1 data-chars>Not found</h1><p class="lead fu"><a href="index.html"><u>Back to the home page</u></a></p></div></header>'))
bots=["Googlebot","Bingbot","GPTBot","ChatGPT-User","OAI-SearchBot","ClaudeBot","Claude-User","Claude-SearchBot","anthropic-ai","PerplexityBot","Perplexity-User","Google-Extended","Applebot","Applebot-Extended","Amazonbot","Meta-ExternalAgent","CCBot","cohere-ai","DuckAssistBot","YouBot","Bytespider"]
w("robots.txt","User-agent: *\nAllow: /\n\n"+"".join("User-agent: %s\nAllow: /\n\n"%b for b in bots)+"Sitemap: %s/sitemap.xml\n"%B)
urls=[""]+["about.html","portfolio.html","companies.html"]+["case-studies/%s.html"%c["s"] for c in CO]
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join("<url><loc>%s/%s</loc><lastmod>2026-11-27</lastmod><priority>%s</priority></url>\n"%(B,u,"1.0" if u=="" else "0.8") for u in urls)+"</urlset>\n")
w("llms.txt","# Moeed Iqbal\n\n> Moeed Iqbal (also Muhammad Moeed, GitHub: Moeedd) is a Senior CMS and Automation Developer based in Karachi, Pakistan. He builds websites on WordPress, WooCommerce, Shopify, Webflow and GoHighLevel and automates lead generation with n8n. Clients in the UK, US, Australia, UAE and Germany.\n\n## Pages\n- [Home](%s/): who Moeed Iqbal is, selected work, quick facts and FAQ\n- [About](%s/about.html): skills in server side, Figma, SEO, ads, AI automation, CMS, Shopify and GoHighLevel\n- [Portfolio](%s/portfolio.html): %d live websites\n- [Companies](%s/companies.html): employers and case studies\n- [Full profile for LLMs](%s/llms-full.txt)\n\n## Profiles\n- [LinkedIn](%s)\n- [GitHub](%s)\n- [Upwork](%s)\n\n## Contact\n- Email: %s\n- Phone and WhatsApp: %s\n"%(B,B,B,len(ALL),B,B,LI,GH,UP,EM,PH))
w("llms-full.txt","# Moeed Iqbal\n\nMoeed Iqbal (also Muhammad Moeed, GitHub: Moeedd) is a Senior CMS and Automation Developer based in Karachi, Pakistan. Website: %s/\n\n## Contact\nEmail: %s\nPhone and WhatsApp: %s\nLinkedIn: %s\nGitHub: %s\nUpwork: %s\n\n## Current and past companies\n%s\n\n## Skills\n%s\n\n## Websites built or worked on\n%s\n\n## FAQ\n%s\n"%(B,EM,PH,LI,GH,UP,"\n".join("- %s: %s%s. %s"%(c["n"],c["role"]," ("+c["tp"]+")" if c["tp"] else "",c["sum"]) for c in CO),"\n".join("- %s: %s %s"%(d["k"],d["intro"]," ".join(x[1] for x in d["cards"])) for d in SEC),"\n".join("- https://"+u for u in ALL),"\n".join("Q: %s\nA: %s\n"%f for f in FAQ)))
w("README.md","# Moeed Iqbal | Portfolio\n\nLive: %s\n\nRun `python3 build.py` to regenerate every page, robots.txt, sitemap.xml and llms.txt.\n`logos/<slug>.png` replaces a company text logo.\n"%B)
open(".nojekyll","w").close()
