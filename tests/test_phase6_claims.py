import hashlib
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SHOPIFY_HEADER = """/*
 * ------------------------------------------------------------
 * IMPORTANT: The contents of this file are auto-generated.
 *
 * This file may be updated by the Shopify admin theme editor
 * or related systems. Please exercise caution as any changes
 * made to this file may be overwritten.
 * ------------------------------------------------------------
 */"""
SHARED_GEL_TEMPLATE = "templates/product.c-new-template.json"
GEL_PREVIEW_TEMPLATE = "templates/product.c-phase6-gel-preview.json"
TEMPLATES = (
    "templates/collection.c-collection-new.json",
    "templates/product.c-eggshell-toothpaste.json",
    "templates/product.c-fluoride-free-tooth.json",
    "templates/product.c-super-paste-2.json",
    "templates/product.c-super-paste-ortho-pack.json",
    GEL_PREVIEW_TEMPLATE,
)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Invalid JSON constant: {value}")


def strict_json(text):
    return json.loads(
        text, object_pairs_hook=unique_object, parse_constant=reject_constant,
    )


def load_template(relative_path):
    text = (ROOT / relative_path).read_text(encoding="utf-8")
    if text.startswith(SHOPIFY_HEADER):
        text = text[len(SHOPIFY_HEADER):]
    return strict_json(text)


def visible_strings(value):
    if isinstance(value, dict):
        for key, child in value.items():
            # JSON object keys such as "premium_grade_image" are implementation
            # identifiers, not storefront copy.
            yield from visible_strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from visible_strings(child)
    elif isinstance(value, str):
        yield value


def active_sections(data):
    return [
        section
        for section in data["sections"].values()
        if not section.get("disabled", False)
    ]


class Phase6ClaimsTest(unittest.TestCase):
    def test_schema_is_strict_json(self):
        path = ROOT / "sections/c-nhap-comparison-v2.liquid"
        schemas = re.findall(r"{%\s*schema\s*%}(.*?){%\s*endschema\s*%}", path.read_text(encoding="utf-8"), re.S)
        self.assertEqual(1, len(schemas))
        self.assertTrue(strict_json(schemas[0])["settings"])

    def test_json_rejects_ambiguous_values(self):
        for text in ('{"settings":{"title":1,"title":2}}', '{"value":NaN}', '/* other */ {}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                strict_json(text)

    def test_shared_perio_template_matches_main_and_gel_view_matches_reviewed_bytes(self):
        pinned = {
            SHARED_GEL_TEMPLATE: "fe37c38048d83fc441a0bb3a9b443ee3c78c02de3327c19ce3b32b72d3a73357",
            GEL_PREVIEW_TEMPLATE: "827a5405983c527c7740d9b987373e23b382f9cc493ff3791666cc49eadb844e",
        }
        for path, expected in pinned.items():
            with self.subTest(template=path):
                self.assertTrue((ROOT / path).is_file(), f"Missing template: {path}")
                self.assertEqual(expected, hashlib.sha256((ROOT / path).read_bytes()).hexdigest())
                self.assertTrue(load_template(path)["sections"])
        for path, disabled in ((SHARED_GEL_TEMPLATE, False), (GEL_PREVIEW_TEMPLATE, True)):
            sections = load_template(path)["sections"]
            for key in ("c_dr_jen_difference_yWMcpP", "c_study_chart_pdp_YVPGxq"):
                with self.subTest(template=path, section=key):
                    self.assertIs(disabled, sections[key].get("disabled", False))

    def test_assigned_templates_are_valid_and_scoped_claims_are_removed(self):
        forbidden = (
            "clinically proven to outperform",
            "can outperform fluoride",
            "first and only naturally-derived",
            "optimal cavity protection",
            "the 10% premium difference",
            "superior performance",
            "higher performance",
            "six times higher levels",
            "10% premium nano-hydroxyapatite",
            "optimal 10% concentration",
            "100% proven ingredients",
            "the exact specification",
            "lower purity",
            "less effective remineralization",
            "patient outcomes",
        )
        for relative_path in TEMPLATES:
            with self.subTest(template=relative_path):
                data = load_template(relative_path)
                copy = "\n".join(
                    visible_strings({"sections": active_sections(data)})
                ).casefold()
                for claim in forbidden:
                    self.assertNotIn(claim, copy)

    def test_claim_only_visual_sections_are_disabled_and_art_references_cleared(self):
        for relative_path in TEMPLATES[1:]:
            data = load_template(relative_path)
            sections = list(data["sections"].values())
            for section in sections:
                section_type = section.get("type")
                if section_type in {
                    "c-dr-jen-difference",
                    "c-study-chart-pdp",
                    "c-study-chart",
                    "c-premium-nhap",
                    "c-nhap-comparison-v2",
                    "c-fluoride-free-pitch",
                    "c-why-ortho-patients",
                    "c-comparison-table",
                }:
                    with self.subTest(template=relative_path, section=section_type):
                        self.assertTrue(section.get("disabled"))
                if section_type == "c-dr-jen-difference":
                    self.assertEqual("", section["settings"]["secondary_text"])
                    for key in (
                        "scientific_image",
                        "scientific_quote",
                        "low_grade_image",
                        "premium_grade_image",
                    ):
                        self.assertEqual("", section["settings"][key])
                if section_type in {"c-study-chart-pdp", "c-study-chart"}:
                    self.assertEqual("", section["settings"]["chart_image"])

    def test_ortho_numeric_and_treatment_accordion_claims_are_removed(self):
        data = load_template("templates/product.c-super-paste-ortho-pack.json")
        product = data["sections"]["c_product_page_rKyTxE"]
        ingredients = product["blocks"]["ingredients_tab_effY3y"]["settings"]
        self.assertEqual("Sodium Fluoride", ingredients["ingredients_s1_item_1_name"])
        all_copy = "\n".join(visible_strings(data)).casefold()
        self.assertNotIn("0.22%", all_copy)
        ortho = data["sections"]["c_why_ortho_patients_m39DVK"]
        self.assertTrue(ortho["disabled"])
        self.assertEqual("", ortho["settings"]["comparison_image"])
        for block in ortho["blocks"].values():
            settings = block["settings"]
            self.assertEqual("", settings["question"])
            self.assertEqual("", settings["answer"])

    def test_scoped_product_comparisons_are_disabled_as_whole_sections(self):
        for relative_path in (
            "templates/product.c-fluoride-free-tooth.json",
            "templates/product.c-super-paste-ortho-pack.json",
        ):
            data = load_template(relative_path)
            comparisons = [
                section
                for section in data["sections"].values()
                if section.get("type") in {"c-nhap-comparison-v2", "c-comparison-table"}
            ]
            self.assertTrue(comparisons)
            self.assertTrue(all(section.get("disabled") for section in comparisons))

    def test_scoped_naturally_derived_badges_are_not_configured(self):
        for relative_path in (
            "templates/product.c-eggshell-toothpaste.json",
            "templates/product.c-fluoride-free-tooth.json",
        ):
            data = load_template(relative_path)
            section = data["sections"]["c_product_page_rKyTxE"]
            self.assertEqual("", section["settings"]["badge_right_2"])

    def test_handoff_documents_admin_and_print_gates(self):
        handoff = (ROOT / "docs/phase-6-claims-handoff.md").read_text()
        for expected in (
            "custom.tag_one",
            "custom.tag_two",
            "custom.list",
            "custom.short_name",
            "20OFF!",
            "drjen-booklet-FINAL-1223.pdf",
            "No print assets were",
            "`product.title`",
            "custom.short_name",
            "assets/nhap-compare--desktop.png",
            "assets/nhap-history.png",
            "page.landing--science.liquid",
            "authorized non-production",
            "BLOCKED",
            "dr-jen-wholesale.myshopify.com",
            "gid://shopify/Product/9670973980948",
            "gid://shopify/Product/8230181667092",
            "gid://shopify/Product/8230181830932",
            "gid://shopify/Product/9504292733204",
            "gid://shopify/Product/10177797161236",
            "gid://shopify/Product/9627119452436",
            "Exact proposed After",
            "Empty string",
            "`og:title` and `twitter:title`",
            "Nothing was written.",
            "Fresh read-only query `ScopedProductSeoRefresh`",
            "`Dr. Jen's Eggshell 10% Nano Hydroxyapatite Toothpaste - 12/24 pack`",
            "`Eggshell toothpaste.`",
            "Both are null/unset for each product.",
            "documentation/transcription error",
            r"</p>\n<p><span>Using triple protection",
            "`\\n` means\none literal U+000A line feed",
        ):
            self.assertIn(expected, handoff)
        self.assertNotIn("null for all six", handoff)


if __name__ == "__main__":
    unittest.main()
