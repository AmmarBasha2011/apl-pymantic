"""مولّد تلقائياً — مكتبة pymantic لـ APL.

مكتبة pymantic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pymantic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYMANTIC_FUNCS = {
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير": "pymantic.parsers.base.BaseParser",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_بلانك_نود": "pymantic.parsers.base.BaseParser.make_blank_node",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_تريبل": "pymantic.parsers.base.BaseParser.make_triple",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_داتاتيب_ليتيرال": "pymantic.parsers.base.BaseParser.make_datatype_literal",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_كواد": "pymantic.parsers.base.BaseParser.make_quad",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_لانجواج_ليتيرال": "pymantic.parsers.base.BaseParser.make_language_literal",
    "بيمانتيك_بارسيرس_أساس_أساس_بارسير_ماك_ناميد_نود": "pymantic.parsers.base.BaseParser.make_named_node",
    "بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير": "pymantic.parsers.jsonld.PyLDLoader",
    "بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بارس_جسون": "pymantic.parsers.jsonld.PyLDLoader.parse_json",
    "بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بروسيس_تريبل_فراجمينت": "pymantic.parsers.jsonld.PyLDLoader.process_triple_fragment",
    "بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_بروسيس_جوبج": "pymantic.parsers.jsonld.PyLDLoader.process_jobj",
    "بيمانتيك_بارسيرس_جسونلد_بي_LD_لودير_ماك_كواد": "pymantic.parsers.jsonld.PyLDLoader.make_quad",
    "بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير": "pymantic.parsers.rdfxml.RDFXMLParser",
    "بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_بارس": "pymantic.parsers.rdfxml.RDFXMLParser.parse",
    "بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_كلارك": "pymantic.parsers.rdfxml.RDFXMLParser.clark",
    "بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير": "pymantic.parsers.lark.base.LarkParser",
    "بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_بارس": "pymantic.parsers.lark.base.LarkParser.parse",
    "بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_بارس_نص": "pymantic.parsers.lark.base.LarkParser.parse_string",
    "بيمانتيك_بارسيرس_لارك_أساس_لارك_بارسير_سطر_حسب_سطر_بارسير": "pymantic.parsers.lark.base.LarkParser.line_by_line_parser",
    "بيمانتيك_بارسيرس_لارك_تورتل_بارس": "pymantic.parsers.lark.turtle.parse",
    "بيمانتيك_بارسيرس_لارك_تورتل_بارس_نص": "pymantic.parsers.lark.turtle.parse_string",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير": "pymantic.parsers.lark.turtle.TurtleTransformer",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_أساس": "pymantic.parsers.lark.turtle.TurtleTransformer.base",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بريفيكس_يد": "pymantic.parsers.lark.turtle.TurtleTransformer.prefix_id",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بريفيكسيد_اسم": "pymantic.parsers.lark.turtle.TurtleTransformer.prefixed_name",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بلانك_نود": "pymantic.parsers.lark.turtle.TurtleTransformer.blank_node",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بلانك_نود_بروبيرتي_قائمة": "pymantic.parsers.lark.turtle.TurtleTransformer.blank_node_property_list",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_بولين_ليتيرال": "pymantic.parsers.lark.turtle.TurtleTransformer.boolean_literal",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_تريبليس": "pymantic.parsers.lark.turtle.TurtleTransformer.triples",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_تورتل_دوك": "pymantic.parsers.lark.turtle.TurtleTransformer.turtle_doc",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_ديكود_يريريف": "pymantic.parsers.lark.turtle.TurtleTransformer.decode_iriref",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_ردف_ليتيرال": "pymantic.parsers.lark.turtle.TurtleTransformer.rdf_literal",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_سبارقل_أساس": "pymantic.parsers.lark.turtle.TurtleTransformer.sparql_base",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_سبارقل_بريفيكس": "pymantic.parsers.lark.turtle.TurtleTransformer.sparql_prefix",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_كوليكتيون": "pymantic.parsers.lark.turtle.TurtleTransformer.collection",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_محمول_وبجيكت_قائمة": "pymantic.parsers.lark.turtle.TurtleTransformer.predicate_object_list",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_نص": "pymantic.parsers.lark.turtle.TurtleTransformer.string",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_نوميريك_ليتيرال": "pymantic.parsers.lark.turtle.TurtleTransformer.numeric_literal",
    "بيمانتيك_بارسيرس_لارك_تورتل_تورتل_ترانسفورمير_يري": "pymantic.parsers.lark.turtle.TurtleTransformer.iri",
    "بيمانتيك_بارسيرس_لارك_تورتل_فاليدات_يري": "pymantic.parsers.lark.turtle.validate_iri",
    "بيمانتيك_بارسيرس_لارك_تورتل_ونباك_محمول_وبجيكت_قائمة": "pymantic.parsers.lark.turtle.unpack_predicate_object_list",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير": "pymantic.parsers.lark.ntriples.NTriplesTransformer",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_بلانك_نود_لابيل": "pymantic.parsers.lark.ntriples.NTriplesTransformer.blank_node_label",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_تريبل": "pymantic.parsers.lark.ntriples.NTriplesTransformer.triple",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_تريبليس_بدء": "pymantic.parsers.lark.ntriples.NTriplesTransformer.triples_start",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_ليتيرال": "pymantic.parsers.lark.ntriples.NTriplesTransformer.literal",
    "بيمانتيك_بارسيرس_لارك_نتريبليس_N_تريبليس_ترانسفورمير_يريريف": "pymantic.parsers.lark.ntriples.NTriplesTransformer.iriref",
    "بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير": "pymantic.parsers.lark.nquads.NQuadsTransformer",
    "بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير_كواد": "pymantic.parsers.lark.nquads.NQuadsTransformer.quad",
    "بيمانتيك_بارسيرس_لارك_نكوادس_N_كوادس_ترانسفورمير_كوادس_بدء": "pymantic.parsers.lark.nquads.NQuadsTransformer.quads_start",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت": "pymantic.primitives.RDFEnvironment",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_اكتيون": "pymantic.primitives.RDFEnvironment.createAction",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بروفيل": "pymantic.primitives.RDFEnvironment.createProfile",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بريفيكس_طبّق": "pymantic.primitives.RDFEnvironment.createPrefixMap",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_بلانك_نود": "pymantic.primitives.RDFEnvironment.createBlankNode",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_تريبل": "pymantic.primitives.RDFEnvironment.createTriple",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_تيرم_طبّق": "pymantic.primitives.RDFEnvironment.createTermMap",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_جراف": "pymantic.primitives.RDFEnvironment.createGraph",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_داتاسيت": "pymantic.primitives.RDFEnvironment.createDataset",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_كواد": "pymantic.primitives.RDFEnvironment.createQuad",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_ليتيرال": "pymantic.primitives.RDFEnvironment.createLiteral",
    "بيمانتيك_بريميتيفيس_RDF_ينفيرونمينت_إنشاء_ناميد_نود": "pymantic.primitives.RDFEnvironment.createNamedNode",
    "بيمانتيك_بريميتيفيس_إلى_كوري": "pymantic.primitives.to_curie",
    "بيمانتيك_بريميتيفيس_بارس_كوري": "pymantic.primitives.parse_curie",
    "بيمانتيك_بريميتيفيس_بارس_كوريس": "pymantic.primitives.parse_curies",
    "بيمانتيك_بريميتيفيس_بروفيل": "pymantic.primitives.Profile",
    "بيمانتيك_بريميتيفيس_بروفيل_ريسولف": "pymantic.primitives.Profile.resolve",
    "بيمانتيك_بريميتيفيس_بروفيل_ضبط_افتراضي_بريفيكس": "pymantic.primitives.Profile.setDefaultPrefix",
    "بيمانتيك_بريميتيفيس_بروفيل_ضبط_افتراضي_فوكابولاري": "pymantic.primitives.Profile.setDefaultVocabulary",
    "بيمانتيك_بريميتيفيس_بروفيل_ضبط_بريفيكس": "pymantic.primitives.Profile.setPrefix",
    "بيمانتيك_بريميتيفيس_بروفيل_ضبط_تيرم": "pymantic.primitives.Profile.setTerm",
    "بيمانتيك_بريميتيفيس_بروفيل_يمبورت_بروفيل": "pymantic.primitives.Profile.importProfile",
    "بيمانتيك_بريميتيفيس_بريفيكس": "pymantic.primitives.Prefix",
    "بيمانتيك_بريميتيفيس_بريفيكس_طبّق": "pymantic.primitives.PrefixMap",
    "بيمانتيك_بريميتيفيس_بريفيكس_طبّق_أضف_كل": "pymantic.primitives.PrefixMap.addAll",
    "بيمانتيك_بريميتيفيس_بريفيكس_طبّق_ريسولف": "pymantic.primitives.PrefixMap.resolve",
    "بيمانتيك_بريميتيفيس_بريفيكس_طبّق_شرينك": "pymantic.primitives.PrefixMap.shrink",
    "بيمانتيك_بريميتيفيس_بريفيكس_طبّق_ضبط_افتراضي": "pymantic.primitives.PrefixMap.setDefault",
    "بيمانتيك_بريميتيفيس_بلانك_نود": "pymantic.primitives.BlankNode",
    "بيمانتيك_بريميتيفيس_بلانك_نود_إلى_NT": "pymantic.primitives.BlankNode.toNT",
    "بيمانتيك_بريميتيفيس_ت_اس_ق": "pymantic.primitives.t_as_q",
    "بيمانتيك_بريميتيفيس_تريبل": "pymantic.primitives.Triple",
    "بيمانتيك_بريميتيفيس_تريبل_إلى_نص": "pymantic.primitives.Triple.toString",
    "بيمانتيك_بريميتيفيس_تيرم_طبّق": "pymantic.primitives.TermMap",
    "بيمانتيك_بريميتيفيس_تيرم_طبّق_أضف_كل": "pymantic.primitives.TermMap.addAll",
    "بيمانتيك_بريميتيفيس_تيرم_طبّق_ريسولف": "pymantic.primitives.TermMap.resolve",
    "بيمانتيك_بريميتيفيس_تيرم_طبّق_شرينك": "pymantic.primitives.TermMap.shrink",
    "بيمانتيك_بريميتيفيس_تيرم_طبّق_ضبط_افتراضي": "pymantic.primitives.TermMap.setDefault",
    "بيمانتيك_بريميتيفيس_جراف": "pymantic.primitives.Graph",
    "بيمانتيك_بريميتيفيس_جراف_أضف": "pymantic.primitives.Graph.add",
    "بيمانتيك_بريميتيفيس_جراف_أضف_اكتيون": "pymantic.primitives.Graph.addAction",
    "بيمانتيك_بريميتيفيس_جراف_أضف_كل": "pymantic.primitives.Graph.addAll",
    "بيمانتيك_بريميتيفيس_جراف_إلى_اري": "pymantic.primitives.Graph.toArray",
    "بيمانتيك_بريميتيفيس_جراف_احذف": "pymantic.primitives.Graph.remove",
    "بيمانتيك_بريميتيفيس_جراف_احذف_مطابقات": "pymantic.primitives.Graph.removeMatches",
    "بيمانتيك_بريميتيفيس_جراف_بريديكاتيس": "pymantic.primitives.Graph.predicates",
    "بيمانتيك_بريميتيفيس_جراف_سوبجيكتس": "pymantic.primitives.Graph.subjects",
    "بيمانتيك_بريميتيفيس_جراف_طابق": "pymantic.primitives.Graph.match",
    "بيمانتيك_بريميتيفيس_جراف_ميرج": "pymantic.primitives.Graph.merge",
    "بيمانتيك_بريميتيفيس_جراف_وبجيكتس": "pymantic.primitives.Graph.objects",
    "بيمانتيك_بريميتيفيس_داتاسيت": "pymantic.primitives.Dataset",
    "بيمانتيك_بريميتيفيس_داتاسيت_أضف": "pymantic.primitives.Dataset.add",
    "بيمانتيك_بريميتيفيس_داتاسيت_أضف_جراف": "pymantic.primitives.Dataset.add_graph",
    "بيمانتيك_بريميتيفيس_داتاسيت_أضف_كل": "pymantic.primitives.Dataset.addAll",
    "بيمانتيك_بريميتيفيس_داتاسيت_إلى_اري": "pymantic.primitives.Dataset.toArray",
    "بيمانتيك_بريميتيفيس_داتاسيت_احذف": "pymantic.primitives.Dataset.remove",
    "بيمانتيك_بريميتيفيس_داتاسيت_احذف_جراف": "pymantic.primitives.Dataset.remove_graph",
    "بيمانتيك_بريميتيفيس_داتاسيت_احذف_مطابقات": "pymantic.primitives.Dataset.removeMatches",
    "بيمانتيك_بريميتيفيس_داتاسيت_طابق": "pymantic.primitives.Dataset.match",
    "بيمانتيك_بريميتيفيس_فهرس": "pymantic.primitives.Index",
    "بيمانتيك_بريميتيفيس_ق_اس_ت": "pymantic.primitives.q_as_t",
    "بيمانتيك_بريميتيفيس_كواد": "pymantic.primitives.Quad",
    "بيمانتيك_بريميتيفيس_لانج_طابق": "pymantic.primitives.lang_match",
    "بيمانتيك_بريميتيفيس_ليتيرال": "pymantic.primitives.Literal",
    "بيمانتيك_بريميتيفيس_ليتيرال_إلى_NT": "pymantic.primitives.Literal.toNT",
    "بيمانتيك_بريميتيفيس_ناميد_نود": "pymantic.primitives.NamedNode",
    "بيمانتيك_بريميتيفيس_ناميد_نود_إلى_NT": "pymantic.primitives.NamedNode.toNT",
    "بيمانتيك_بريميتيفيس_هل_لانجواج": "pymantic.primitives.is_language",
    "بيمانتيك_ردف_URL_ريتريفال_خطأ": "pymantic.rdf.URLRetrievalError",
    "بيمانتيك_ردف_تشيك_وبجيكتس": "pymantic.rdf.check_objects",
    "بيمانتيك_ردف_ريجيستير_كلاس": "pymantic.rdf.register_class",
    "بيمانتيك_ردف_ريساورك": "pymantic.rdf.Resource",
    "بيمانتيك_ردف_ريساورك_اس": "pymantic.rdf.Resource.as_",
    "بيمانتيك_ردف_ريساورك_انسخ": "pymantic.rdf.Resource.copy",
    "بيمانتيك_ردف_ريساورك_بار_ليتيرالس": "pymantic.rdf.Resource.bare_literals",
    "بيمانتيك_ردف_ريساورك_جديد": "pymantic.rdf.Resource.new",
    "بيمانتيك_ردف_ريساورك_جلب_سكالار": "pymantic.rdf.Resource.get_scalar",
    "بيمانتيك_ردف_ريساورك_ريسولف": "pymantic.rdf.Resource.resolve",
    "بيمانتيك_ردف_ريساورك_كلاسيفي": "pymantic.rdf.Resource.classify",
    "بيمانتيك_ردف_ريساورك_هل_ا": "pymantic.rdf.Resource.is_a",
    "بيمانتيك_ردف_ريساورك_وبجيكت_من": "pymantic.rdf.Resource.object_of",
    "بيمانتيك_ردف_ريساورك_وبجيكتس": "pymantic.rdf.Resource.objects",
    "بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_داتاتيب": "pymantic.rdf.Resource.objects_by_datatype",
    "بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_لانج": "pymantic.rdf.Resource.objects_by_lang",
    "بيمانتيك_ردف_ريساورك_وبجيكتس_حسب_نوع": "pymantic.rdf.Resource.objects_by_type",
    "بيمانتيك_ردف_ريساورك_يراس": "pymantic.rdf.Resource.erase",
    "بيمانتيك_ردف_ريساورك_ين_جراف": "pymantic.rdf.Resource.in_graph",
    "بيمانتيك_ردف_قائمة": "pymantic.rdf.List",
    "بيمانتيك_ردف_قائمة_هل_قائمة": "pymantic.rdf.List.is_list",
    "بيمانتيك_ردف_ليتيراليز": "pymantic.rdf.literalize",
    "بيمانتيك_ردف_ميتا_ريساورك": "pymantic.rdf.MetaResource",
    "بيمانتيك_ردف_وبجيكتيفي_قيمة": "pymantic.rdf.objectify_value",
    "بيمانتيك_سبارقل_باتشابل_جراف_ستور": "pymantic.sparql.PatchableGraphStore",
    "بيمانتيك_سبارقل_باتشابل_جراف_ستور_باتش": "pymantic.sparql.PatchableGraphStore.patch",
    "بيمانتيك_سبارقل_تشانجيسيت": "pymantic.sparql.changeset",
    "بيمانتيك_سبارقل_ديفيرينسيس": "pymantic.sparql.differences",
    "بيمانتيك_سبارقل_ريفي": "pymantic.sparql.reify",
    "بيمانتيك_سبارقل_سبارقل_سيرفير": "pymantic.sparql.SPARQLServer",
    "بيمانتيك_سبارقل_سبارقل_سيرفير_حدّث": "pymantic.sparql.SPARQLServer.update",
    "بيمانتيك_سبارقل_سبارقل_سيرفير_كويري": "pymantic.sparql.SPARQLServer.query",
    "بيمانتيك_سبارقل_سبارقل_كويري_استثناء": "pymantic.sparql.SPARQLQueryException",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور": "pymantic.sparql.UpdateableGraphStore",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_احذف": "pymantic.sparql.UpdateableGraphStore.delete",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_بوت": "pymantic.sparql.UpdateableGraphStore.put",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_بوست": "pymantic.sparql.UpdateableGraphStore.post",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_جلب": "pymantic.sparql.UpdateableGraphStore.get",
    "بيمانتيك_سبارقل_وبداتيبل_جراف_ستور_ريكويست_ورل": "pymantic.sparql.UpdateableGraphStore.request_url",
    "بيمانتيك_سبارقل_ونكنون_سبارقل_ريتورن_نوع_استثناء": "pymantic.sparql.UnknownSPARQLReturnTypeException",
    "بيمانتيك_سيرياليزيرس_افتراضي_بنود_اسم_جينيراتور": "pymantic.serializers.default_bnode_name_generator",
    "بيمانتيك_سيرياليزيرس_تورتل_ريبر": "pymantic.serializers.turtle_repr",
    "بيمانتيك_سيرياليزيرس_تورتل_مرتب_ناميس": "pymantic.serializers.turtle_sorted_names",
    "بيمانتيك_سيرياليزيرس_تورتل_نص_يسكاب": "pymantic.serializers.turtle_string_escape",
    "بيمانتيك_سيرياليزيرس_سيرياليز_تورتل": "pymantic.serializers.serialize_turtle",
    "بيمانتيك_سيرياليزيرس_سيرياليز_نتريبليس": "pymantic.serializers.serialize_ntriples",
    "بيمانتيك_سيرياليزيرس_سيرياليز_نكوادس": "pymantic.serializers.serialize_nquads",
    "بيمانتيك_سيرياليزيرس_نت_يسكاب": "pymantic.serializers.nt_escape",
    "بيمانتيك_سيرياليزيرس_يسكاب_بريفيكس_لوكال": "pymantic.serializers.escape_prefix_local",
    "بيمانتيك_وتيل_بروسيس_يسكاب": "pymantic.util.process_escape",
    "بيمانتيك_وتيل_بيرسينت_ديكود": "pymantic.util.percent_decode",
    "بيمانتيك_وتيل_بيرسينت_ينكود": "pymantic.util.percent_encode",
    "بيمانتيك_وتيل_جراوبير": "pymantic.util.grouper",
    "بيمانتيك_وتيل_دي": "pymantic.util.de",
    "بيمانتيك_وتيل_ديكود_ليتيرال": "pymantic.util.decode_literal",
    "بيمانتيك_وتيل_سمارت_ورلجوين": "pymantic.util.smart_urljoin",
    "بيمانتيك_وتيل_كوت_نورماليزيد_يري": "pymantic.util.quote_normalized_iri",
    "بيمانتيك_وتيل_نورماليز_يري": "pymantic.util.normalize_iri",
    "بيمانتيك_وتيل_واحد_ور_لاشيء": "pymantic.util.one_or_none",
    "بيمانتيك_وتيل_ين": "pymantic.util.en",
}

PYMANTIC_CONSTS = {
    "بيمانتيك_بارسيرس_ردفكسمل_ردفكسمل_بارسير_RDF_TYPE": "pymantic.parsers.rdfxml.RDFXMLParser.RDF_TYPE",
    "بيمانتيك_بارسيرس_لارك_تورتل_RDF_FIRST": "pymantic.parsers.lark.turtle.RDF_FIRST",
    "بيمانتيك_بارسيرس_لارك_تورتل_RDF_NIL": "pymantic.parsers.lark.turtle.RDF_NIL",
    "بيمانتيك_بارسيرس_لارك_تورتل_RDF_REST": "pymantic.parsers.lark.turtle.RDF_REST",
    "بيمانتيك_بارسيرس_لارك_تورتل_RDF_TYPE": "pymantic.parsers.lark.turtle.RDF_TYPE",
    "بيمانتيك_بارسيرس_لارك_تورتل_XSD_بولين": "pymantic.parsers.lark.turtle.XSD_BOOLEAN",
    "بيمانتيك_بارسيرس_لارك_تورتل_XSD_داوبل": "pymantic.parsers.lark.turtle.XSD_DOUBLE",
    "بيمانتيك_بارسيرس_لارك_تورتل_XSD_ديسيمال": "pymantic.parsers.lark.turtle.XSD_DECIMAL",
    "بيمانتيك_بارسيرس_لارك_تورتل_XSD_نص": "pymantic.parsers.lark.turtle.XSD_STRING",
    "بيمانتيك_بارسيرس_لارك_تورتل_XSD_ينتيجير": "pymantic.parsers.lark.turtle.XSD_INTEGER",
    "بيمانتيك_بريميتيفيس_XSD": "pymantic.primitives.XSD",
}

IMPORT_MODULES = ['pymantic', 'pymantic.parsers.base', 'pymantic.parsers.jsonld', 'pymantic.parsers.lark.base', 'pymantic.parsers.lark.nquads', 'pymantic.parsers.lark.ntriples', 'pymantic.parsers.lark.turtle', 'pymantic.parsers.rdfxml', 'pymantic.primitives', 'pymantic.rdf', 'pymantic.serializers', 'pymantic.sparql', 'pymantic.util']
IMPORT_CHECK = r"(?<![\w.])(?:pymantic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYMANTIC_HELP = [
    "# pymantic - مكتبة pymantic للغة APL",
]

_PYMANTIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pymantic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYMANTIC_CONSTS:
        return PYMANTIC_CONSTS[word]
    if word in PYMANTIC_FUNCS:
        return PYMANTIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYMANTIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYMANTIC_TOKEN.sub(_pymantic_replace, text)
