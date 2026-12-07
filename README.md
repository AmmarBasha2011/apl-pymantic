# مكتبة pymantic للغة APL

مكتبة pymantic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pymantic`.

## التثبيت

```
عمار مكتبة تحميل pymantic
```

أو من داخل مشروعك:

```apl
استورد pymantic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pymantic`، فلازم تكون متسطبة:

```
pip install pymantic
```

## الكلمات اللي بتضيفها

**189 عنصراً عربياً** (الدوال: 178، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير` | `pymantic.parsers.base.BaseParser` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_بلانك_نود` | `pymantic.parsers.base.BaseParser.make_blank_node` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_تريبل` | `pymantic.parsers.base.BaseParser.make_triple` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_داتاتيب_ليتيرال` | `pymantic.parsers.base.BaseParser.make_datatype_literal` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_كواد` | `pymantic.parsers.base.BaseParser.make_quad` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_لانجواج_ليتيرال` | `pymantic.parsers.base.BaseParser.make_language_literal` | دالة |
| `بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_ناميد_نود` | `pymantic.parsers.base.BaseParser.make_named_node` | دالة |
| `بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير` | `pymantic.parsers.jsonld.PyLDLoader` | دالة |
| `بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بارس_جسون` | `pymantic.parsers.jsonld.PyLDLoader.parse_json` | دالة |
| `بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بروسيس_تريبل_فراجمينت` | `pymantic.parsers.jsonld.PyLDLoader.process_triple_fragment` | دالة |
| `بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بروسيس_جوبج` | `pymantic.parsers.jsonld.PyLDLoader.process_jobj` | دالة |
| `بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_ماك_كواد` | `pymantic.parsers.jsonld.PyLDLoader.make_quad` | دالة |
| `بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير` | `pymantic.parsers.rdfxml.RDFXMLParser` | دالة |
| `بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_بارس` | `pymantic.parsers.rdfxml.RDFXMLParser.parse` | دالة |
| `بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_كلارك` | `pymantic.parsers.rdfxml.RDFXMLParser.clark` | دالة |
| `بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير` | `pymantic.parsers.lark.base.LarkParser` | دالة |
| `بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_بارس` | `pymantic.parsers.lark.base.LarkParser.parse` | دالة |
| `بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_بارس_نص` | `pymantic.parsers.lark.base.LarkParser.parse_string` | دالة |
| `بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_سطر_حسب_سطر_بارسير` | `pymantic.parsers.lark.base.LarkParser.line_by_line_parser` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_بارس` | `pymantic.parsers.lark.turtle.parse` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_بارس_نص` | `pymantic.parsers.lark.turtle.parse_string` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير` | `pymantic.parsers.lark.turtle.TurtleTransformer` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_أساس` | `pymantic.parsers.lark.turtle.TurtleTransformer.base` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بريفيكس_يد` | `pymantic.parsers.lark.turtle.TurtleTransformer.prefix_id` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بريفيكسيد_اسم` | `pymantic.parsers.lark.turtle.TurtleTransformer.prefixed_name` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بلانك_نود` | `pymantic.parsers.lark.turtle.TurtleTransformer.blank_node` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بلانك_نود_بروبيرتي_قائمة` | `pymantic.parsers.lark.turtle.TurtleTransformer.blank_node_property_list` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بولين_ليتيرال` | `pymantic.parsers.lark.turtle.TurtleTransformer.boolean_literal` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_تريبليس` | `pymantic.parsers.lark.turtle.TurtleTransformer.triples` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_تورتل_دوك` | `pymantic.parsers.lark.turtle.TurtleTransformer.turtle_doc` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_ديكود_يريريف` | `pymantic.parsers.lark.turtle.TurtleTransformer.decode_iriref` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_ردف_ليتيرال` | `pymantic.parsers.lark.turtle.TurtleTransformer.rdf_literal` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_سبارقل_أساس` | `pymantic.parsers.lark.turtle.TurtleTransformer.sparql_base` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_سبارقل_بريفيكس` | `pymantic.parsers.lark.turtle.TurtleTransformer.sparql_prefix` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_كوليكتيون` | `pymantic.parsers.lark.turtle.TurtleTransformer.collection` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_محمول_وبجيكت_قائمة` | `pymantic.parsers.lark.turtle.TurtleTransformer.predicate_object_list` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_نص` | `pymantic.parsers.lark.turtle.TurtleTransformer.string` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_نوميريك_ليتيرال` | `pymantic.parsers.lark.turtle.TurtleTransformer.numeric_literal` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_يري` | `pymantic.parsers.lark.turtle.TurtleTransformer.iri` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_فاليدات_يري` | `pymantic.parsers.lark.turtle.validate_iri` | دالة |
| `بيمانتيك_بارسيرس_لارك_تورتل_ونباك_محمول_وبجيكت_قائمة` | `pymantic.parsers.lark.turtle.unpack_predicate_object_list` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير` | `pymantic.parsers.lark.ntriples.NTriplesTransformer` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_بلانك_نود_لابيل` | `pymantic.parsers.lark.ntriples.NTriplesTransformer.blank_node_label` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_تريبل` | `pymantic.parsers.lark.ntriples.NTriplesTransformer.triple` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_تريبليس_بدء` | `pymantic.parsers.lark.ntriples.NTriplesTransformer.triples_start` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_ليتيرال` | `pymantic.parsers.lark.ntriples.NTriplesTransformer.literal` | دالة |
| `بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_يريريف` | `pymantic.parsers.lark.ntriples.NTriplesTransformer.iriref` | دالة |
| `بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير` | `pymantic.parsers.lark.nquads.NQuadsTransformer` | دالة |
| `بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير_كواد` | `pymantic.parsers.lark.nquads.NQuadsTransformer.quad` | دالة |
| `بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير_كوادس_بدء` | `pymantic.parsers.lark.nquads.NQuadsTransformer.quads_start` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت` | `pymantic.primitives.RDFEnvironment` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_اكتيون` | `pymantic.primitives.RDFEnvironment.createAction` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بروفيل` | `pymantic.primitives.RDFEnvironment.createProfile` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بريفيكس_طبّق` | `pymantic.primitives.RDFEnvironment.createPrefixMap` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بلانك_نود` | `pymantic.primitives.RDFEnvironment.createBlankNode` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_تريبل` | `pymantic.primitives.RDFEnvironment.createTriple` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_تيرم_طبّق` | `pymantic.primitives.RDFEnvironment.createTermMap` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_جراف` | `pymantic.primitives.RDFEnvironment.createGraph` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_داتاسيت` | `pymantic.primitives.RDFEnvironment.createDataset` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_كواد` | `pymantic.primitives.RDFEnvironment.createQuad` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_ليتيرال` | `pymantic.primitives.RDFEnvironment.createLiteral` | دالة |
| `بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_ناميد_نود` | `pymantic.primitives.RDFEnvironment.createNamedNode` | دالة |
| `بيمانتيك_بريميتيفيس_إلى_كوري` | `pymantic.primitives.to_curie` | دالة |
| `بيمانتيك_بريميتيفيس_بارس_كوري` | `pymantic.primitives.parse_curie` | دالة |
| `بيمانتيك_بريميتيفيس_بارس_كوريس` | `pymantic.primitives.parse_curies` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل` | `pymantic.primitives.Profile` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_ريسولف` | `pymantic.primitives.Profile.resolve` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_ضبط_افتراضي_بريفيكس` | `pymantic.primitives.Profile.setDefaultPrefix` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_ضبط_افتراضي_فوكابولاري` | `pymantic.primitives.Profile.setDefaultVocabulary` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_ضبط_بريفيكس` | `pymantic.primitives.Profile.setPrefix` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_ضبط_تيرم` | `pymantic.primitives.Profile.setTerm` | دالة |
| `بيمانتيك_بريميتيفيس_بروفيل_يمبورت_بروفيل` | `pymantic.primitives.Profile.importProfile` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس` | `pymantic.primitives.Prefix` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس_طبّق` | `pymantic.primitives.PrefixMap` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس_طبّق_أضف_كل` | `pymantic.primitives.PrefixMap.addAll` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس_طبّق_ريسولف` | `pymantic.primitives.PrefixMap.resolve` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس_طبّق_شرينك` | `pymantic.primitives.PrefixMap.shrink` | دالة |
| `بيمانتيك_بريميتيفيس_بريفيكس_طبّق_ضبط_افتراضي` | `pymantic.primitives.PrefixMap.setDefault` | دالة |
| `بيمانتيك_بريميتيفيس_بلانك_نود` | `pymantic.primitives.BlankNode` | دالة |
| `بيمانتيك_بريميتيفيس_بلانك_نود_إلى_NT` | `pymantic.primitives.BlankNode.toNT` | دالة |
| `بيمانتيك_بريميتيفيس_ت_اس_ق` | `pymantic.primitives.t_as_q` | دالة |
| `بيمانتيك_بريميتيفيس_تريبل` | `pymantic.primitives.Triple` | دالة |
| `بيمانتيك_بريميتيفيس_تريبل_إلى_نص` | `pymantic.primitives.Triple.toString` | دالة |
| `بيمانتيك_بريميتيفيس_تيرم_طبّق` | `pymantic.primitives.TermMap` | دالة |
| `بيمانتيك_بريميتيفيس_تيرم_طبّق_أضف_كل` | `pymantic.primitives.TermMap.addAll` | دالة |
| `بيمانتيك_بريميتيفيس_تيرم_طبّق_ريسولف` | `pymantic.primitives.TermMap.resolve` | دالة |
| `بيمانتيك_بريميتيفيس_تيرم_طبّق_شرينك` | `pymantic.primitives.TermMap.shrink` | دالة |
| `بيمانتيك_بريميتيفيس_تيرم_طبّق_ضبط_افتراضي` | `pymantic.primitives.TermMap.setDefault` | دالة |
| `بيمانتيك_بريميتيفيس_جراف` | `pymantic.primitives.Graph` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_أضف` | `pymantic.primitives.Graph.add` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_أضف_اكتيون` | `pymantic.primitives.Graph.addAction` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_أضف_كل` | `pymantic.primitives.Graph.addAll` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_إلى_اري` | `pymantic.primitives.Graph.toArray` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_احذف` | `pymantic.primitives.Graph.remove` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_احذف_مطابقات` | `pymantic.primitives.Graph.removeMatches` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_بريديكاتيس` | `pymantic.primitives.Graph.predicates` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_سوبجيكتس` | `pymantic.primitives.Graph.subjects` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_طابق` | `pymantic.primitives.Graph.match` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_ميرج` | `pymantic.primitives.Graph.merge` | دالة |
| `بيمانتيك_بريميتيفيس_جراف_وبجيكتس` | `pymantic.primitives.Graph.objects` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت` | `pymantic.primitives.Dataset` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_أضف` | `pymantic.primitives.Dataset.add` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_أضف_جراف` | `pymantic.primitives.Dataset.add_graph` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_أضف_كل` | `pymantic.primitives.Dataset.addAll` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_إلى_اري` | `pymantic.primitives.Dataset.toArray` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_احذف` | `pymantic.primitives.Dataset.remove` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_احذف_جراف` | `pymantic.primitives.Dataset.remove_graph` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_احذف_مطابقات` | `pymantic.primitives.Dataset.removeMatches` | دالة |
| `بيمانتيك_بريميتيفيس_داتاسيت_طابق` | `pymantic.primitives.Dataset.match` | دالة |
| `بيمانتيك_بريميتيفيس_فهرس` | `pymantic.primitives.Index` | دالة |
| `بيمانتيك_بريميتيفيس_ق_اس_ت` | `pymantic.primitives.q_as_t` | دالة |
| `بيمانتيك_بريميتيفيس_كواد` | `pymantic.primitives.Quad` | دالة |
| `بيمانتيك_بريميتيفيس_لانج_طابق` | `pymantic.primitives.lang_match` | دالة |
| `بيمانتيك_بريميتيفيس_ليتيرال` | `pymantic.primitives.Literal` | دالة |
| `بيمانتيك_بريميتيفيس_ليتيرال_إلى_NT` | `pymantic.primitives.Literal.toNT` | دالة |
| `بيمانتيك_بريميتيفيس_ناميد_نود` | `pymantic.primitives.NamedNode` | دالة |
| `بيمانتيك_بريميتيفيس_ناميد_نود_إلى_NT` | `pymantic.primitives.NamedNode.toNT` | دالة |
| `بيمانتيك_بريميتيفيس_هل_لانجواج` | `pymantic.primitives.is_language` | دالة |
| `بيمانتيك_ردف_URL_ريتريفال_خطأ` | `pymantic.rdf.URLRetrievalError` | دالة |
| `بيمانتيك_ردف_تشيك_وبجيكتس` | `pymantic.rdf.check_objects` | دالة |
| `بيمانتيك_ردف_ريجيستير_كلاس` | `pymantic.rdf.register_class` | دالة |
| `بيمانتيك_ردف_ريساورك` | `pymantic.rdf.Resource` | دالة |
| `بيمانتيك_ردف_ريساورك_اس` | `pymantic.rdf.Resource.as_` | دالة |
| `بيمانتيك_ردف_ريساورك_انسخ` | `pymantic.rdf.Resource.copy` | دالة |
| `بيمانتيك_ردف_ريساورك_بار_ليتيرالس` | `pymantic.rdf.Resource.bare_literals` | دالة |
| `بيمانتيك_ردف_ريساورك_جديد` | `pymantic.rdf.Resource.new` | دالة |
| `بيمانتيك_ردف_ريساورك_جلب_سكالار` | `pymantic.rdf.Resource.get_scalar` | دالة |
| `بيمانتيك_ردف_ريساورك_ريسولف` | `pymantic.rdf.Resource.resolve` | دالة |
| `بيمانتيك_ردف_ريساورك_كلاسيفي` | `pymantic.rdf.Resource.classify` | دالة |
| `بيمانتيك_ردف_ريساورك_هل_ا` | `pymantic.rdf.Resource.is_a` | دالة |
| `بيمانتيك_ردف_ريساورك_وبجيكت_من` | `pymantic.rdf.Resource.object_of` | دالة |
| `بيمانتيك_ردف_ريساورك_وبجيكتس` | `pymantic.rdf.Resource.objects` | دالة |
| `بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_داتاتيب` | `pymantic.rdf.Resource.objects_by_datatype` | دالة |
| `بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_لانج` | `pymantic.rdf.Resource.objects_by_lang` | دالة |
| `بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_نوع` | `pymantic.rdf.Resource.objects_by_type` | دالة |
| `بيمانتيك_ردف_ريساورك_يراس` | `pymantic.rdf.Resource.erase` | دالة |
| `بيمانتيك_ردف_ريساورك_ين_جراف` | `pymantic.rdf.Resource.in_graph` | دالة |
| `بيمانتيك_ردف_قائمة` | `pymantic.rdf.List` | دالة |
| `بيمانتيك_ردف_قائمة_هل_قائمة` | `pymantic.rdf.List.is_list` | دالة |
| `بيمانتيك_ردف_ليتيراليز` | `pymantic.rdf.literalize` | دالة |
| `بيمانتيك_ردف_ميتا_ريساورك` | `pymantic.rdf.MetaResource` | دالة |
| `بيمانتيك_ردف_وبجيكتيفي_قيمة` | `pymantic.rdf.objectify_value` | دالة |
| `بيمانتيك_سبارقل_باتشابل_جراف_ستور` | `pymantic.sparql.PatchableGraphStore` | دالة |
| `بيمانتيك_سبارقل_باتشابل_جراف_ستور_باتش` | `pymantic.sparql.PatchableGraphStore.patch` | دالة |
| `بيمانتيك_سبارقل_تشانجيسيت` | `pymantic.sparql.changeset` | دالة |
| `بيمانتيك_سبارقل_ديفيرينسيس` | `pymantic.sparql.differences` | دالة |
| `بيمانتيك_سبارقل_ريفي` | `pymantic.sparql.reify` | دالة |
| `بيمانتيك_سبارقل_سبارقل_سيرفير` | `pymantic.sparql.SPARQLServer` | دالة |
| `بيمانتيك_سبارقل_سبارقل_سيرفير_حدّث` | `pymantic.sparql.SPARQLServer.update` | دالة |
| `بيمانتيك_سبارقل_سبارقل_سيرفير_كويري` | `pymantic.sparql.SPARQLServer.query` | دالة |
| `بيمانتيك_سبارقل_سبارقل_كويري_استثناء` | `pymantic.sparql.SPARQLQueryException` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور` | `pymantic.sparql.UpdateableGraphStore` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_احذف` | `pymantic.sparql.UpdateableGraphStore.delete` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_بوت` | `pymantic.sparql.UpdateableGraphStore.put` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_بوست` | `pymantic.sparql.UpdateableGraphStore.post` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_جلب` | `pymantic.sparql.UpdateableGraphStore.get` | دالة |
| `بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_ريكويست_ورل` | `pymantic.sparql.UpdateableGraphStore.request_url` | دالة |
| `بيمانتيك_سبارقل_ونكنون_سبارقل_ريتورن_نوع_استثناء` | `pymantic.sparql.UnknownSPARQLReturnTypeException` | دالة |
| `بيمانتيك_سيرياليزيرس_افتراضي_بنود_اسم_جينيراتور` | `pymantic.serializers.default_bnode_name_generator` | دالة |
| `بيمانتيك_سيرياليزيرس_تورتل_ريبر` | `pymantic.serializers.turtle_repr` | دالة |
| `بيمانتيك_سيرياليزيرس_تورتل_مرتب_ناميس` | `pymantic.serializers.turtle_sorted_names` | دالة |
| `بيمانتيك_سيرياليزيرس_تورتل_نص_يسكاب` | `pymantic.serializers.turtle_string_escape` | دالة |
| `بيمانتيك_سيرياليزيرس_سيرياليز_تورتل` | `pymantic.serializers.serialize_turtle` | دالة |
| `بيمانتيك_سيرياليزيرس_سيرياليز_نتريبليس` | `pymantic.serializers.serialize_ntriples` | دالة |
| `بيمانتيك_سيرياليزيرس_سيرياليز_نكوادس` | `pymantic.serializers.serialize_nquads` | دالة |
| `بيمانتيك_سيرياليزيرس_نت_يسكاب` | `pymantic.serializers.nt_escape` | دالة |
| `بيمانتيك_سيرياليزيرس_يسكاب_بريفيكس_لوكال` | `pymantic.serializers.escape_prefix_local` | دالة |
| `بيمانتيك_وتيل_بروسيس_يسكاب` | `pymantic.util.process_escape` | دالة |
| `بيمانتيك_وتيل_بيرسينت_ديكود` | `pymantic.util.percent_decode` | دالة |
| `بيمانتيك_وتيل_بيرسينت_ينكود` | `pymantic.util.percent_encode` | دالة |
| `بيمانتيك_وتيل_جراوبير` | `pymantic.util.grouper` | دالة |
| `بيمانتيك_وتيل_دي` | `pymantic.util.de` | دالة |
| `بيمانتيك_وتيل_ديكود_ليتيرال` | `pymantic.util.decode_literal` | دالة |
| `بيمانتيك_وتيل_سمارت_ورلجوين` | `pymantic.util.smart_urljoin` | دالة |
| `بيمانتيك_وتيل_كوت_نورماليزيد_يري` | `pymantic.util.quote_normalized_iri` | دالة |
| `بيمانتيك_وتيل_نورماليز_يري` | `pymantic.util.normalize_iri` | دالة |
| `بيمانتيك_وتيل_واحد_ور_لاشيء` | `pymantic.util.one_or_none` | دالة |
| `بيمانتيك_وتيل_ين` | `pymantic.util.en` | دالة |
| `بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_RDF_TYPE` | `pymantic.parsers.rdfxml.RDFXMLParser.RDF_TYPE` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_RDF_FIRST` | `pymantic.parsers.lark.turtle.RDF_FIRST` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_RDF_NIL` | `pymantic.parsers.lark.turtle.RDF_NIL` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_RDF_REST` | `pymantic.parsers.lark.turtle.RDF_REST` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_RDF_TYPE` | `pymantic.parsers.lark.turtle.RDF_TYPE` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_XSD_بولين` | `pymantic.parsers.lark.turtle.XSD_BOOLEAN` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_XSD_داوبل` | `pymantic.parsers.lark.turtle.XSD_DOUBLE` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_XSD_ديسيمال` | `pymantic.parsers.lark.turtle.XSD_DECIMAL` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_XSD_نص` | `pymantic.parsers.lark.turtle.XSD_STRING` | ثابت |
| `بيمانتيك_بارسيرس_لارك_تورتل_XSD_ينتيجير` | `pymantic.parsers.lark.turtle.XSD_INTEGER` | ثابت |
| `بيمانتيك_بريميتيفيس_XSD` | `pymantic.primitives.XSD` | ثابت |
