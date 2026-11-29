project = "RK3588 Vision Deployment Kit"
author = "EdgeModelLab"
release = "1.0"

extensions = ["myst_parser"]
myst_enable_extensions = ["colon_fence"]
master_doc = "index"
exclude_patterns = ["_build"]

html_theme = "sphinx_rtd_theme"
html_title = "RK3588 Vision Deployment Kit"
html_theme_options = {
    "navigation_depth": 3,
    "collapse_navigation": False,
    "titles_only": False,
}
html_baseurl = "https://anguoyang.github.io/rk3588-vision-kit-sample/zh/"
language = "zh_CN"


# --- SEO: meta description for the landing page (added by sag line 2026-11-30) ---
DESCRIPTION = 'RK3588 RKNN 部署入门套件：真机实测的模型基准、版本矩阵与可运行样例，帮你把边缘 AI 视觉应用更快跑上 RK3588 板卡。'

def _seo_meta(app, pagename, templatename, context, doctree):
    if pagename == "index":
        context["metatags"] = context.get("metatags", "") + '<meta name="description" content="' + DESCRIPTION + '" />'

def setup(app):
    app.connect("html-page-context", _seo_meta)
