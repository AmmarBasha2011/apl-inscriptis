Last updated: 2026-12-04

# مكتبة inscriptis للغة APL

مكتبة inscriptis للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `inscriptis`.

## التثبيت

```
عمار مكتبة تحميل inscriptis
```

أو من داخل مشروعك:

```apl
استورد inscriptis
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `inscriptis`، فلازم تكون متسطبة:

```
pip install inscriptis
```

## الكلمات اللي بتضيفها

**121 عنصراً عربياً** (الدوال: 102، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينسكريبتيس_انوتاتيون_انوتاتيون` | `inscriptis.annotation.Annotation` | دالة |
| `ينسكريبتيس_انوتاتيون_اوتبوت_انوتاتيون_بروسيسور` | `inscriptis.annotation.output.AnnotationProcessor` | دالة |
| `ينسكريبتيس_انوتاتيون_اوتبوت_سورفاك_سورفاك_يكستراكتور` | `inscriptis.annotation.output.surface.SurfaceExtractor` | دالة |
| `ينسكريبتيس_انوتاتيون_اوتبوت_كسمل_كسمل_يكستراكتور` | `inscriptis.annotation.output.xml.XmlExtractor` | دالة |
| `ينسكريبتيس_انوتاتيون_اوتبوت_هتمل_هتمل_يكستراكتور` | `inscriptis.annotation.output.html.HtmlExtractor` | دالة |
| `ينسكريبتيس_انوتاتيون_بارسير_ابلي_انوتاتيون` | `inscriptis.annotation.parser.ApplyAnnotation` | دالة |
| `ينسكريبتيس_انوتاتيون_بارسير_ابلي_انوتاتيون_ابلي` | `inscriptis.annotation.parser.ApplyAnnotation.apply` | دالة |
| `ينسكريبتيس_انوتاتيون_بارسير_انوتاتيون_موديل` | `inscriptis.annotation.parser.AnnotationModel` | دالة |
| `ينسكريبتيس_انوتاتيون_هوريزونتال_شيفت` | `inscriptis.annotation.horizontal_shift` | دالة |
| `ينسكريبتيس_جلب_انوتاتيد_نص` | `inscriptis.get_annotated_text` | دالة |
| `ينسكريبتيس_جلب_نص` | `inscriptis.get_text` | دالة |
| `ينسكريبتيس_سيرفيك_ويب_بدء` | `inscriptis.service.web.start` | دالة |
| `ينسكريبتيس_سيرفيك_ويب_جلب_فيرسيون_استدعاء` | `inscriptis.service.web.get_version_call` | دالة |
| `ينسكريبتيس_سيرفيك_ويب_جلب_نص_استدعاء` | `inscriptis.service.web.get_text_call` | دالة |
| `ينسكريبتيس_سيرفيك_ويب_فهرس` | `inscriptis.service.web.index` | دالة |
| `ينسكريبتيس_كلي_ينسكريبت_بارس_كوماند_سطر` | `inscriptis.cli.inscript.parse_command_line` | دالة |
| `ينسكريبتيس_كلي_ينسكريبت_جلب_بوستبروسيسور` | `inscriptis.cli.inscript.get_postprocessor` | دالة |
| `ينسكريبتيس_كلي_ينسكريبت_جلب_هتمل_كونتينت` | `inscriptis.cli.inscript.get_html_content` | دالة |
| `ينسكريبتيس_كلي_ينسكريبت_كلي` | `inscriptis.cli.inscript.cli` | دالة |
| `ينسكريبتيس_موديل_إعداد_بارسير_إعداد` | `inscriptis.model.config.ParserConfig` | دالة |
| `ينسكريبتيس_موديل_إعداد_بارسير_إعداد_بارس_ا` | `inscriptis.model.config.ParserConfig.parse_a` | دالة |
| `ينسكريبتيس_موديل_اتريبوت_اتريبوت` | `inscriptis.model.attribute.Attribute` | دالة |
| `ينسكريبتيس_موديل_اتريبوت_اتريبوت_ابلي_اتريبوتيس` | `inscriptis.model.attribute.Attribute.apply_attributes` | دالة |
| `ينسكريبتيس_موديل_اتريبوت_اتريبوت_ميرج_اتريبوت_طبّق` | `inscriptis.model.attribute.Attribute.merge_attribute_map` | دالة |
| `ينسكريبتيس_موديل_اتريبوت_ميرج_فونكتيون` | `inscriptis.model.attribute.merge_function` | دالة |
| `ينسكريبتيس_موديل_تابل_بلوكس_نوت_نورماليزيد_خطأ` | `inscriptis.model.table.BlocksNotNormalizedError` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل` | `inscriptis.model.table.Table` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_أضف_رو` | `inscriptis.model.table.Table.add_row` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_أضف_سيل` | `inscriptis.model.table.Table.add_cell` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_اوتبوت_حد_خطأ` | `inscriptis.model.table.TableOutputLimitError` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_جلب_انوتاتيونس` | `inscriptis.model.table.Table.get_annotations` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_جلب_نص` | `inscriptis.model.table.Table.get_text` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_رو` | `inscriptis.model.table.TableRow` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_رو_جلب_نص` | `inscriptis.model.table.TableRow.get_text` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_سيل` | `inscriptis.model.table.TableCell` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_سيل_جلب_انوتاتيونس` | `inscriptis.model.table.TableCell.get_annotations` | دالة |
| `ينسكريبتيس_موديل_تابل_تابل_سيل_نورماليز_بلوكس` | `inscriptis.model.table.TableCell.normalize_blocks` | دالة |
| `ينسكريبتيس_موديل_تابل_فروزين_خطأ` | `inscriptis.model.table.FrozenError` | دالة |
| `ينسكريبتيس_موديل_تاج_ا_تاج_ا_بدء_هاندلير` | `inscriptis.model.tag.a_tag.a_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_ا_تاج_ا_نهاية_هاندلير` | `inscriptis.model.tag.a_tag.a_end_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_بر_تاج_بر_بدء_هاندلير` | `inscriptis.model.tag.br_tag.br_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_تابل_تاج_تابل_بدء_هاندلير` | `inscriptis.model.tag.table_tag.table_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_تابل_تاج_تابل_نهاية_هاندلير` | `inscriptis.model.tag.table_tag.table_end_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_تابل_تاج_تد_بدء_هاندلير` | `inscriptis.model.tag.table_tag.td_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_تابل_تاج_تد_نهاية_هاندلير` | `inscriptis.model.tag.table_tag.td_end_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_تابل_تاج_تر_بدء_هاندلير` | `inscriptis.model.tag.table_tag.tr_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_جلب_بوليت` | `inscriptis.model.tag.list_tag.get_bullet` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_لي_بدء_هاندلير` | `inscriptis.model.tag.list_tag.li_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_بدء_هاندلير` | `inscriptis.model.tag.list_tag.ol_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_بدء_هاندلير_2` | `inscriptis.model.tag.list_tag.ul_start_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_نهاية_هاندلير` | `inscriptis.model.tag.list_tag.ol_end_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_ول_نهاية_هاندلير_2` | `inscriptis.model.tag.list_tag.ul_end_handler` | دالة |
| `ينسكريبتيس_موديل_تاج_كوستوم_هتمل_تاج_هاندلير_مابينج` | `inscriptis.model.tag.CustomHtmlTagHandlerMapping` | دالة |
| `ينسكريبتيس_موديل_تاج_يمج_تاج_يمج_بدء_هاندلير` | `inscriptis.model.tag.img_tag.img_start_handler` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس` | `inscriptis.model.canvas.prefix.Prefix` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_احذف_آخر_بريفيكس` | `inscriptis.model.canvas.prefix.Prefix.remove_last_prefix` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_اسحب_التالي_بوليت` | `inscriptis.model.canvas.prefix.Prefix.pop_next_bullet` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بريفيكس_بريفيكس_ريجيستير_بريفيكس` | `inscriptis.model.canvas.prefix.Prefix.register_prefix` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك` | `inscriptis.model.canvas.block.Block` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_جديد_بلوك` | `inscriptis.model.canvas.block.Block.new_block` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج` | `inscriptis.model.canvas.block.Block.merge` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج_بر_نص` | `inscriptis.model.canvas.block.Block.merge_pre_text` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_ميرج_نورمال_نص` | `inscriptis.model.canvas.block.Block.merge_normal_text` | دالة |
| `ينسكريبتيس_موديل_كانفاس_بلوك_بلوك_هل_يمبتي` | `inscriptis.model.canvas.block.Block.is_empty` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس` | `inscriptis.model.canvas.Canvas` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_أغلق_بلوك` | `inscriptis.model.canvas.Canvas.close_block` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_أغلق_تاج` | `inscriptis.model.canvas.Canvas.close_tag` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_افتح_بلوك` | `inscriptis.model.canvas.Canvas.open_block` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_افتح_تاج` | `inscriptis.model.canvas.Canvas.open_tag` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب` | `inscriptis.model.canvas.Canvas.write` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب_نيولين` | `inscriptis.model.canvas.Canvas.write_newline` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_اكتب_ونكونسوميد_بوليت` | `inscriptis.model.canvas.Canvas.write_unconsumed_bullet` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_جلب_نص` | `inscriptis.model.canvas.Canvas.get_text` | دالة |
| `ينسكريبتيس_موديل_كانفاس_كانفاس_فلوش_ينلين` | `inscriptis.model.canvas.Canvas.flush_inline` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس` | `inscriptis.model.css.CssParse` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_بادينج_بدء` | `inscriptis.model.css.CssParse.attr_padding_start` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_بادينج_يسار` | `inscriptis.model.css.CssParse.attr_padding_left` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_ديسبلي` | `inscriptis.model.css.CssParse.attr_display` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_ستيل` | `inscriptis.model.css.CssParse.attr_style` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_فيرتيكال_اليجن` | `inscriptis.model.css.CssParse.attr_vertical_align` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_بعد` | `inscriptis.model.css.CssParse.attr_margin_after` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_بوتوم` | `inscriptis.model.css.CssParse.attr_margin_bottom` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_توب` | `inscriptis.model.css.CssParse.attr_margin_top` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_مارجين_قبل` | `inscriptis.model.css.CssParse.attr_margin_before` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_هوريزونتال_اليجن` | `inscriptis.model.css.CssParse.attr_horizontal_align` | دالة |
| `ينسكريبتيس_موديل_كس_كس_بارس_اتر_وهيت_سباك` | `inscriptis.model.css.CssParse.attr_white_space` | دالة |
| `ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_هتمل_دوكومينت_حالة` | `inscriptis.model.html_document_state.HtmlDocumentState` | دالة |
| `ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_هتمل_دوكومينت_حالة_ابلي_ستارتاج_لياوت` | `inscriptis.model.html_document_state.HtmlDocumentState.apply_starttag_layout` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت` | `inscriptis.model.html_element.HtmlElement` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_اكتب` | `inscriptis.model.html_element.HtmlElement.write` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_اكتب_فيرباتيم_نص` | `inscriptis.model.html_element.HtmlElement.write_verbatim_text` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_جلب_ريفينيد_هتمل_يليمينت` | `inscriptis.model.html_element.HtmlElement.get_refined_html_element` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_ضبط_تاج` | `inscriptis.model.html_element.HtmlElement.set_tag` | دالة |
| `ينسكريبتيس_موديل_هتمل_يليمينت_هتمل_يليمينت_ضبط_كانفاس` | `inscriptis.model.html_element.HtmlElement.set_canvas` | دالة |
| `ينسكريبتيس_هتمل_بروبيرتيس_ديسبلي` | `inscriptis.html_properties.Display` | دالة |
| `ينسكريبتيس_هتمل_بروبيرتيس_فيرتيكال_اليجنمينت` | `inscriptis.html_properties.VerticalAlignment` | دالة |
| `ينسكريبتيس_هتمل_بروبيرتيس_هوريزونتال_اليجنمينت` | `inscriptis.html_properties.HorizontalAlignment` | دالة |
| `ينسكريبتيس_هتمل_بروبيرتيس_هوريزونتال_اليجنمينت_فورمات` | `inscriptis.html_properties.HorizontalAlignment.format` | دالة |
| `ينسكريبتيس_هتمل_بروبيرتيس_وهيت_سباك` | `inscriptis.html_properties.WhiteSpace` | دالة |
| `ينسكريبتيس_هتمل_ينجين_ينسكريبتيس` | `inscriptis.html_engine.Inscriptis` | دالة |
| `ينسكريبتيس_هتمل_ينجين_ينسكريبتيس_جلب_انوتاتيونس` | `inscriptis.html_engine.Inscriptis.get_annotations` | دالة |
| `ينسكريبتيس_هتمل_ينجين_ينسكريبتيس_جلب_نص` | `inscriptis.html_engine.Inscriptis.get_text` | دالة |
| `ينسكريبتيس_TYPE_تشيكينج` | `inscriptis.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_كلي_ينسكريبت_افتراضي_MAX_TABLE_اوتبوت_SIZE` | `inscriptis.cli.inscript.DEFAULT_MAX_TABLE_OUTPUT_SIZE` | ثابت |
| `ينسكريبتيس_كلي_ينسكريبت_افتراضي_USER_AGENT` | `inscriptis.cli.inscript.DEFAULT_USER_AGENT` | ثابت |
| `ينسكريبتيس_كلي_ينسكريبت_افتراضي_مهلة` | `inscriptis.cli.inscript.DEFAULT_TIMEOUT` | ثابت |
| `ينسكريبتيس_كلي_ينسكريبت_افتراضي_ينكودينج` | `inscriptis.cli.inscript.DEFAULT_ENCODING` | ثابت |
| `ينسكريبتيس_موديل_إعداد_TYPE_تشيكينج` | `inscriptis.model.config.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_موديل_إعداد_افتراضي_CSS_بروفيل_NAME` | `inscriptis.model.config.DEFAULT_CSS_PROFILE_NAME` | ثابت |
| `ينسكريبتيس_موديل_إعداد_افتراضي_MAX_TABLE_اوتبوت_SIZE` | `inscriptis.model.config.DEFAULT_MAX_TABLE_OUTPUT_SIZE` | ثابت |
| `ينسكريبتيس_موديل_تابل_TYPE_تشيكينج` | `inscriptis.model.table.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_موديل_تابل_افتراضي_MAX_TABLE_اوتبوت_SIZE` | `inscriptis.model.table.DEFAULT_MAX_TABLE_OUTPUT_SIZE` | ثابت |
| `ينسكريبتيس_موديل_تاج_TYPE_تشيكينج` | `inscriptis.model.tag.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_موديل_تاج_قائمة_تاج_UL_كاونتير_LEN` | `inscriptis.model.tag.list_tag.UL_COUNTER_LEN` | ثابت |
| `ينسكريبتيس_موديل_كانفاس_بريفيكس_MAX_رينديريد_بادينج` | `inscriptis.model.canvas.prefix.MAX_RENDERED_PADDING` | ثابت |
| `ينسكريبتيس_موديل_كانفاس_بلوك_TYPE_تشيكينج` | `inscriptis.model.canvas.block.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_موديل_كس_MAX_CSS_LEN` | `inscriptis.model.css.MAX_CSS_LEN` | ثابت |
| `ينسكريبتيس_موديل_كس_MAX_EM_LEN` | `inscriptis.model.css.MAX_EM_LEN` | ثابت |
| `ينسكريبتيس_موديل_هتمل_دوكومينت_حالة_TYPE_تشيكينج` | `inscriptis.model.html_document_state.TYPE_CHECKING` | ثابت |
| `ينسكريبتيس_ميتاداتا_باكاج` | `inscriptis.metadata.PACKAGE` | ثابت |
| `ينسكريبتيس_هتمل_ينجين_TYPE_تشيكينج` | `inscriptis.html_engine.TYPE_CHECKING` | ثابت |
