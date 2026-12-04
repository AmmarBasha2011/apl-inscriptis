"""مولّد تلقائياً — مكتبة inscriptis لـ APL.

مكتبة inscriptis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inscriptis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INSCRIPTIS_FUNCS = {
    "ينسكريبتيس_انوتاتيون_انوتاتيون": "inscriptis.annotation.Annotation",
    "ينسكريبتيس_انوتاتيون_اوتبوت_انوتاتيون_بروسيسور": "inscriptis.annotation.output.AnnotationProcessor",
    "ينسكريبتيس_انوتاتيون_اوتبوت_سورفاك_سورفاك_يكستراكتور": "inscriptis.annotation.output.surface.SurfaceExtractor",
    "ينسكريبتيس_انوتاتيون_اوتبوت_كسمل_كسمل_يكستراكتور": "inscriptis.annotation.output.xml.XmlExtractor",
    "ينسكريبتيس_انوتاتيون_اوتبوت_هتمل_هتمل_يكستراكتور": "inscriptis.annotation.output.html.HtmlExtractor",
    "ينسكريبتيس_انوتاتيون_بارسير_ابلي_انوتاتيون": "inscriptis.annotation.parser.ApplyAnnotation",
    "ينسكريبتيس_انوتاتيون_بارسير_ابلي_انوتاتيون_ابلي": "inscriptis.annotation.parser.ApplyAnnotation.apply",
    "ينسكريبتيس_انوتاتيون_بارسير_انوتاتيون_موديل": "inscriptis.annotation.parser.AnnotationModel",
    "ينسكريبتيس_انوتاتيون_هوريزونتال_شيفت": "inscriptis.annotation.horizontal_shift",
    "ينسكريبتيس_جلب_انوتاتيد_نص": "inscriptis.get_annotated_text",
    "ينسكريبتيس_جلب_نص": "inscriptis.get_text",
    "ينسكريبتيس_سيرفيك_ويب_بدء": "inscriptis.service.web.start",
    "ينسكريبتيس_سيرفيك_ويب_جلب_فيرسيون_استدعاء": "inscriptis.service.web.get_version_call",
    "ينسكريبتيس_سيرفيك_ويب_جلب_نص_استدعاء": "inscriptis.service.web.get_text_call",
    "ينسكريبتيس_سيرفيك_ويب_فهرس": "inscriptis.service.web.index",
    "ينسكريبتيس_كلي_ينسكريبت_بارس_كوماند_سطر": "inscriptis.cli.inscript.parse_command_line",
    "ينسكريبتيس_كلي_ينسكريبت_جلب_بوستبروسيسور": "inscriptis.cli.inscript.get_postprocessor",
    "ينسكريبتيس_كلي_ينسكريبت_جلب_هتمل_كونتينت": "inscriptis.cli.inscript.get_html_content",
    "ينسكريبتيس_كلي_ينسكريبت_كلي": "inscriptis.cli.inscript.cli",
    "ينسكريبتيس_موديل_إعداد_بارسير_إعداد": "inscriptis.model.config.ParserConfig",
    "ينسكريبتيس_موديل_إعداد_بارسير_إعداد_بارس_ا": "inscriptis.model.config.ParserConfig.parse_a",
    "ينسكريبتيس_موديل_اتريبوت_اتريبوت": "inscriptis.model.attribute.Attribute",
    "ينسكريبتيس_موديل_اتريبوت_اتريبوت_ابلي_اتريبوتيس": "inscriptis.model.attribute.Attribute.apply_attributes",
    "ينسكريبتيس_موديل_اتريبوت_اتريبوت_ميرج_اتريبوت_طبّق": "inscriptis.model.attribute.Attribute.merge_attribute_map",
    "ينسكريبتيس_موديل_اتريبوت_ميرج_فونكتيون": "inscriptis.model.attribute.merge_function",
    "ينسكريبتيس_موديل_تابل_بلوكس_نوت_نورماليزيد_خطأ": "inscriptis.model.table.BlocksNotNormalizedError",
    "ينسكريبتيس_موديل_تابل_تابل": "inscriptis.model.table.Table",
    "ينسكريبتيس_موديل_تابل_تابل_أضف_رو": "inscriptis.model.table.Table.add_row",
    "ينسكريبتيس_موديل_تابل_تابل_أضف_سيل": "inscriptis.model.table.Table.add_cell",
    "ينسكريبتيس_موديل_تابل_تابل_اوتبوت_حد_خطأ": "inscriptis.model.table.TableOutputLimitError",
    "ينسكريبتيس_موديل_تابل_تابل_جلب_انوتاتيونس": "inscriptis.model.table.Table.get_annotations",
    "ينسكريبتيس_موديل_تابل_تابل_جلب_نص": "inscriptis.model.table.Table.get_text",
    "ينسكريبتيس_موديل_تابل_تابل_رو": "inscriptis.model.table.TableRow",
    "ينسكريبتيس_موديل_تابل_تابل_رو_جلب_نص": "inscriptis.model.table.TableRow.get_text",
    "ينسكريبتيس_موديل_تابل_تابل_سيل": "inscriptis.model.table.TableCell",
    "ينسكريبتيس_موديل_تابل_تابل_سيل_جلب_انوتاتيونس": "inscriptis.model.table.TableCell.get_annotations",
    "ينسكريبتيس_موديل_تابل_تابل_سيل_نورماليز_بلوكس": "inscriptis.model.table.TableCell.normalize_blocks",
    "ينسكريبتيس_موديل_تابل_فروزين_خطأ": "inscriptis.model.table.FrozenError",
    "ينسكريبتيس_موديل_تاج_ا_تاج_ا_بدء_هاندلير": "inscriptis.model.tag.a_tag.a_start_handler",
    "ينسكريبتيس_موديل_تاج_ا_تاج_ا_نهاية_هاندلير": "inscriptis.model.tag.a_tag.a_end_handler",
    "ينسكريبتيس_موديل_تاج_بر_تاج_بر_بدء_هاندلير": "inscriptis.model.tag.br_tag.br_start_handler",
    "ينسكريبتيس_موديل_تاج_تابل_تاج_تابل_بدء_هاندلير": "inscriptis.model.tag.table_tag.table_start_handler",
    "ينسكريبتيس_موديل_تاج_تابل_تاج_تابل_نهاية_هاندلير": "inscriptis.model.tag.table_tag.table_end_handler",
    "ينسكريبتيس_موديل_تاج_تابل_تاج_تد_بدء_هاندلير": "inscriptis.model.tag.table_tag.td_start_handler",
    "ينسكريبتيس_موديل_تاج_تابل_تاج_تد_نهاية_هاندلير": "inscriptis.model.tag.table_tag.td_end_handler",
    "ينسكريبتيس_موديل_تاج_تابل_تاج_تر_بدء_هاندلير": "inscriptis.model.tag.table_tag.tr_start_handler",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_جلب_بوليت": "inscriptis.model.tag.list_tag.get_bullet",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_لي_بدء_هاندلير": "inscriptis.model.tag.list_tag.li_start_handler",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_بدء_هاندلير": "inscriptis.model.tag.list_tag.ol_start_handler",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_بدء_هاندلير_2": "inscriptis.model.tag.list_tag.ul_start_handler",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_نهاية_هاندلير": "inscriptis.model.tag.list_tag.ol_end_handler",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_نهاية_هاندلير_2": "inscriptis.model.tag.list_tag.ul_end_handler",
    "ينسكريبتيس_موديل_تاج_كوستوم_هتمل_تاج_هاندلير_مابينج": "inscriptis.model.tag.CustomHtmlTagHandlerMapping",
    "ينسكريبتيس_موديل_تاج_يمج_تاج_يمج_بدء_هاندلير": "inscriptis.model.tag.img_tag.img_start_handler",
    "ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس": "inscriptis.model.canvas.prefix.Prefix",
    "ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_احذف_آخر_بريفيكس": "inscriptis.model.canvas.prefix.Prefix.remove_last_prefix",
    "ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_اسحب_التالي_بوليت": "inscriptis.model.canvas.prefix.Prefix.pop_next_bullet",
    "ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_ريجيستير_بريفيكس": "inscriptis.model.canvas.prefix.Prefix.register_prefix",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك": "inscriptis.model.canvas.block.Block",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_جديد_بلوك": "inscriptis.model.canvas.block.Block.new_block",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج": "inscriptis.model.canvas.block.Block.merge",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج_بر_نص": "inscriptis.model.canvas.block.Block.merge_pre_text",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج_نورمال_نص": "inscriptis.model.canvas.block.Block.merge_normal_text",
    "ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_هل_يمبتي": "inscriptis.model.canvas.block.Block.is_empty",
    "ينسكريبتيس_موديل_كانفاس_كانفاس": "inscriptis.model.canvas.Canvas",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_أغلق_بلوك": "inscriptis.model.canvas.Canvas.close_block",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_أغلق_تاج": "inscriptis.model.canvas.Canvas.close_tag",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_افتح_بلوك": "inscriptis.model.canvas.Canvas.open_block",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_افتح_تاج": "inscriptis.model.canvas.Canvas.open_tag",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب": "inscriptis.model.canvas.Canvas.write",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب_نيولين": "inscriptis.model.canvas.Canvas.write_newline",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب_ونكونسوميد_بوليت": "inscriptis.model.canvas.Canvas.write_unconsumed_bullet",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_جلب_نص": "inscriptis.model.canvas.Canvas.get_text",
    "ينسكريبتيس_موديل_كانفاس_كانفاس_فلوش_ينلين": "inscriptis.model.canvas.Canvas.flush_inline",
    "ينسكريبتيس_موديل_كس_كس_بارس": "inscriptis.model.css.CssParse",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_بادينج_بدء": "inscriptis.model.css.CssParse.attr_padding_start",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_بادينج_يسار": "inscriptis.model.css.CssParse.attr_padding_left",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_ديسبلي": "inscriptis.model.css.CssParse.attr_display",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_ستيل": "inscriptis.model.css.CssParse.attr_style",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_فيرتيكال_اليجن": "inscriptis.model.css.CssParse.attr_vertical_align",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_بعد": "inscriptis.model.css.CssParse.attr_margin_after",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_بوتوم": "inscriptis.model.css.CssParse.attr_margin_bottom",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_توب": "inscriptis.model.css.CssParse.attr_margin_top",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_قبل": "inscriptis.model.css.CssParse.attr_margin_before",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_هوريزونتال_اليجن": "inscriptis.model.css.CssParse.attr_horizontal_align",
    "ينسكريبتيس_موديل_كس_كس_بارس_اتر_وهيت_سباك": "inscriptis.model.css.CssParse.attr_white_space",
    "ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_هتمل_دوكومينت_حالة": "inscriptis.model.html_document_state.HtmlDocumentState",
    "ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_هتمل_دوكومينت_حالة_ابلي_ستارتاج_لياوت": "inscriptis.model.html_document_state.HtmlDocumentState.apply_starttag_layout",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت": "inscriptis.model.html_element.HtmlElement",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_اكتب": "inscriptis.model.html_element.HtmlElement.write",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_اكتب_فيرباتيم_نص": "inscriptis.model.html_element.HtmlElement.write_verbatim_text",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_جلب_ريفينيد_هتمل_يليمينت": "inscriptis.model.html_element.HtmlElement.get_refined_html_element",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_ضبط_تاج": "inscriptis.model.html_element.HtmlElement.set_tag",
    "ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_ضبط_كانفاس": "inscriptis.model.html_element.HtmlElement.set_canvas",
    "ينسكريبتيس_هتمل_بروبيرتيس_ديسبلي": "inscriptis.html_properties.Display",
    "ينسكريبتيس_هتمل_بروبيرتيس_فيرتيكال_اليجنمينت": "inscriptis.html_properties.VerticalAlignment",
    "ينسكريبتيس_هتمل_بروبيرتيس_هوريزونتال_اليجنمينت": "inscriptis.html_properties.HorizontalAlignment",
    "ينسكريبتيس_هتمل_بروبيرتيس_هوريزونتال_اليجنمينت_فورمات": "inscriptis.html_properties.HorizontalAlignment.format",
    "ينسكريبتيس_هتمل_بروبيرتيس_وهيت_سباك": "inscriptis.html_properties.WhiteSpace",
    "ينسكريبتيس_هتمل_ينجين_ينسكريبتيس": "inscriptis.html_engine.Inscriptis",
    "ينسكريبتيس_هتمل_ينجين_ينسكريبتيس_جلب_انوتاتيونس": "inscriptis.html_engine.Inscriptis.get_annotations",
    "ينسكريبتيس_هتمل_ينجين_ينسكريبتيس_جلب_نص": "inscriptis.html_engine.Inscriptis.get_text",
}

INSCRIPTIS_CONSTS = {
    "ينسكريبتيس_TYPE_تشيكينج": "inscriptis.TYPE_CHECKING",
    "ينسكريبتيس_كلي_ينسكريبت_افتراضي_MAX_TABLE_اوتبوت_SIZE": "inscriptis.cli.inscript.DEFAULT_MAX_TABLE_OUTPUT_SIZE",
    "ينسكريبتيس_كلي_ينسكريبت_افتراضي_USER_AGENT": "inscriptis.cli.inscript.DEFAULT_USER_AGENT",
    "ينسكريبتيس_كلي_ينسكريبت_افتراضي_مهلة": "inscriptis.cli.inscript.DEFAULT_TIMEOUT",
    "ينسكريبتيس_كلي_ينسكريبت_افتراضي_ينكودينج": "inscriptis.cli.inscript.DEFAULT_ENCODING",
    "ينسكريبتيس_موديل_إعداد_TYPE_تشيكينج": "inscriptis.model.config.TYPE_CHECKING",
    "ينسكريبتيس_موديل_إعداد_افتراضي_CSS_بروفيل_NAME": "inscriptis.model.config.DEFAULT_CSS_PROFILE_NAME",
    "ينسكريبتيس_موديل_إعداد_افتراضي_MAX_TABLE_اوتبوت_SIZE": "inscriptis.model.config.DEFAULT_MAX_TABLE_OUTPUT_SIZE",
    "ينسكريبتيس_موديل_تابل_TYPE_تشيكينج": "inscriptis.model.table.TYPE_CHECKING",
    "ينسكريبتيس_موديل_تابل_افتراضي_MAX_TABLE_اوتبوت_SIZE": "inscriptis.model.table.DEFAULT_MAX_TABLE_OUTPUT_SIZE",
    "ينسكريبتيس_موديل_تاج_TYPE_تشيكينج": "inscriptis.model.tag.TYPE_CHECKING",
    "ينسكريبتيس_موديل_تاج_قائمة_تاج_UL_كاونتير_LEN": "inscriptis.model.tag.list_tag.UL_COUNTER_LEN",
    "ينسكريبتيس_موديل_كانفاس_بريفيكس_MAX_رينديريد_بادينج": "inscriptis.model.canvas.prefix.MAX_RENDERED_PADDING",
    "ينسكريبتيس_موديل_كانفاس_بلوك_TYPE_تشيكينج": "inscriptis.model.canvas.block.TYPE_CHECKING",
    "ينسكريبتيس_موديل_كس_MAX_CSS_LEN": "inscriptis.model.css.MAX_CSS_LEN",
    "ينسكريبتيس_موديل_كس_MAX_EM_LEN": "inscriptis.model.css.MAX_EM_LEN",
    "ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_TYPE_تشيكينج": "inscriptis.model.html_document_state.TYPE_CHECKING",
    "ينسكريبتيس_ميتاداتا_باكاج": "inscriptis.metadata.PACKAGE",
    "ينسكريبتيس_هتمل_ينجين_TYPE_تشيكينج": "inscriptis.html_engine.TYPE_CHECKING",
}

IMPORT_MODULES = ['inscriptis', 'inscriptis.annotation', 'inscriptis.annotation.output', 'inscriptis.annotation.output.html', 'inscriptis.annotation.output.surface', 'inscriptis.annotation.output.xml', 'inscriptis.annotation.parser', 'inscriptis.cli.inscript', 'inscriptis.html_engine', 'inscriptis.html_properties', 'inscriptis.metadata', 'inscriptis.model.attribute', 'inscriptis.model.canvas', 'inscriptis.model.canvas.block', 'inscriptis.model.canvas.prefix', 'inscriptis.model.config', 'inscriptis.model.css', 'inscriptis.model.html_document_state', 'inscriptis.model.html_element', 'inscriptis.model.table', 'inscriptis.model.tag', 'inscriptis.model.tag.a_tag', 'inscriptis.model.tag.br_tag', 'inscriptis.model.tag.img_tag', 'inscriptis.model.tag.list_tag', 'inscriptis.model.tag.table_tag', 'inscriptis.service.web']
IMPORT_CHECK = r"(?<![\w.])(?:inscriptis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INSCRIPTIS_HELP = [
    "# inscriptis - مكتبة inscriptis للغة APL",
]

_INSCRIPTIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inscriptis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INSCRIPTIS_CONSTS:
        return INSCRIPTIS_CONSTS[word]
    if word in INSCRIPTIS_FUNCS:
        return INSCRIPTIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INSCRIPTIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INSCRIPTIS_TOKEN.sub(_inscriptis_replace, text)
