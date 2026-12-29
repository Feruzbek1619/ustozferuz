import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("slop_lint", ROOT / "skills/agent-verification/scripts/slop_lint.py")
sl = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = sl
spec.loader.exec_module(sl)

EMOJI = chr(0x1F680)
EM_DASH = chr(0x2014)
ARROW = chr(0x2192)
CHECK = chr(0x2713)


def codes(text, path="x.tsx"):
    return {f.code for f in sl.check_text(path, text)}


class RulesTest(unittest.TestCase):
    def test_clean_component_passes(self):
        clean = ('<section className="bg-surface text-primary p-6">\n'
                 '  <h1 className="text-display">Invoices for March</h1>\n'
                 '  <button className="transition-colors duration-200">Send invoice</button>\n'
                 '</section>\n')
        self.assertEqual(sl.check_text("x.tsx", clean), [])

    def test_emoji_dash_arrow_unicode_icon(self):
        self.assertIn("emoji", codes(f"<span>{EMOJI} Fast</span>"))
        self.assertIn("dash-arrow", codes(f"<p>Fast {EM_DASH} simple</p>"))
        self.assertIn("dash-arrow", codes(f"<a>Start {ARROW}</a>"))
        self.assertIn("unicode-icon", codes(f"<li>{CHECK} Unlimited projects</li>"))

    def test_purple_gradient_tailwind_and_css(self):
        self.assertIn("purple-gradient", codes('<div className="bg-gradient-to-r from-purple-500 to-cyan-400">'))
        self.assertIn("purple-gradient", codes("background: linear-gradient(90deg, #7c3aed, #06b6d4);", "a.css"))
        self.assertNotIn("purple-gradient", codes("background: linear-gradient(90deg, #f97316, #facc15);", "a.css"))

    def test_gradient_text_and_headline_accent(self):
        self.assertIn("gradient-text", codes('<span className="bg-clip-text text-transparent">AI</span>'))
        self.assertIn("headline-accent", codes('<h1>Build <span class="accent">faster</span></h1>', "a.html"))
        self.assertNotIn("headline-accent", codes("<h1>Build faster</h1>", "a.html"))

    def test_motion_rules(self):
        self.assertIn("transition-all", codes('<a className="transition-all">'))
        self.assertIn("transition-all", codes("a { transition: all .3s; }", "a.css"))
        self.assertIn("bounce", codes("transition-timing-function: cubic-bezier(0.68, -0.55, 0.27, 1.55);", "a.css"))
        self.assertIn("bounce", codes("curve: Curves.bounceOut,", "a.dart"))

    def test_copy_rules(self):
        self.assertIn("banned-cta", codes("<button>Submit</button>"))
        self.assertIn("banned-cta", codes("child: Text('OK'),", "a.dart"))
        self.assertIn("oops", codes("toast('Oops! Something went wrong')"))
        self.assertIn("oops", codes("<p>Что-то пошло не так</p>"))
        self.assertIn("hype", codes("<p>Unlock the power of your data</p>"))
        self.assertIn("lorem", codes("<p>Lorem ipsum dolor sit amet</p>"))
        self.assertNotIn("banned-cta", codes("<button>Save changes</button>"))

    def test_code_smells(self):
        self.assertIn("magic-z", codes('<div className="z-[9999]">'))
        self.assertIn("raw-hex", codes('<div className="bg-[#1a1a1a] p-4">'))
        self.assertIn("default-palette", codes('<button className="bg-blue-500">'))
        self.assertIn("caps-eyebrow", codes('<p className="uppercase tracking-widest text-xs">'))
        self.assertIn("glass", codes('<div className="backdrop-blur-xl bg-white/10">'))
        self.assertIn("blob", codes('<div className="absolute -top-20 blur-3xl bg-pink-400">'))

    def test_grid_and_type(self):
        found = sl.check_text("a.tsx", '<div className="p-[13px] mt-[16px] text-[10px]">')
        self.assertEqual({f.code for f in found}, {"off-grid", "tiny-text"})
        self.assertIn("tiny-text", codes("style: TextStyle(fontSize: 10),", "a.dart"))
        many = "\n".join(f".c{i} {{ font-size: {12 + i}px; }}" for i in range(10))
        self.assertIn("type-scale", codes(many, "a.css"))
        self.assertIn("default-combo", codes(":root { --bg: #F4F1EA; --accent: #D97757; }", "a.css"))

    def test_ignore_marker(self):
        self.assertEqual(sl.check_text("a.tsx", "<button>OK</button> {/* slop-lint: ignore, system dialog */}"), [])


    def test_assets_and_icons(self):
        self.assertIn("ai-cliche-icon", codes('import { Sparkles } from "lucide-react";'))
        self.assertNotIn("ai-cliche-icon", codes('import { Send } from "lucide-react";'))
        self.assertIn("letter-logo", codes('<a href="https://t.me/x">TG</a>'))
        self.assertIn("placeholder-image", codes('<img src="https://picsum.photos/400/300">'))
        self.assertNotIn("placeholder-image", codes('<img src="/img/hall.jpg">'))
        self.assertIn("icon-mix", codes('import { Send } from "lucide-react";\nimport { HomeIcon } from "@heroicons/react/24/outline";'))
        self.assertNotIn("icon-mix", codes('import { Send, Home } from "lucide-react";'))

    def test_hover_shadow_fonts(self):
        self.assertIn("hover-only-action", codes('<div className="opacity-0 group-hover:opacity-100">'))
        self.assertIn("heavy-shadow", codes('<div className="rounded-xl shadow-2xl">'))
        self.assertNotIn("heavy-shadow", codes('<div className="rounded-xl shadow-sm">'))
        css = "h1{font-family:'Playfair Display',serif}\np{font-family:Inter,sans-serif}\ncode{font-family:'Fira Code',monospace}"
        self.assertIn("font-mix", codes(css, "a.css"))
        self.assertNotIn("font-mix", codes("h1{font-family:Onest,sans-serif}\np{font-family:Inter,sans-serif}", "a.css"))

    def test_icon_every_row_warns_when_every_row_starts_with_icon(self):
        svg = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
        rows = "".join(f"  <li>{svg} Item {n}</li>\n" for n in range(5))
        self.assertIn("icon-every-row", codes(f"<ul>\n{rows}</ul>\n", "a.html"))
        icons = ["CheckIcon", "StarIcon", "SendIcon", "HomeIcon", "CalendarIcon"]
        jsx_rows = "".join(f"  <li><{name} /> Item {n}</li>\n" for n, name in enumerate(icons))
        self.assertIn("icon-every-row", codes(f"<ul>\n{jsx_rows}</ul>\n"))
        comp_rows = "".join(f'  <FeatureRow icon={{Check}} title="Item {n}" />\n' for n in range(5))
        self.assertIn("icon-every-row", codes(f"<div>\n{comp_rows}</div>\n"))

    def test_icon_every_row_passes_mixed_short_and_plain_lists(self):
        svg = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
        mixed = (f"<ul><li>{svg} One</li><li>{svg} Two</li>"
                 "<li>Three</li><li>Four</li><li>Five</li></ul>")
        self.assertNotIn("icon-every-row", codes(mixed, "a.html"))
        short = "<ul>" + "".join(f"<li>{svg} Item {n}</li>" for n in range(4)) + "</ul>"
        self.assertNotIn("icon-every-row", codes(short, "a.html"))
        plain = "<ul>" + "".join(f"<li>Item {n}</li>" for n in range(5)) + "</ul>"
        self.assertNotIn("icon-every-row", codes(plain, "a.html"))

    def test_icon_every_row_ignores_checkbox_avatar_user_and_disabled_show_icon(self):
        checkbox_rows = "".join(f"  <li><Checkbox /> Task {n}</li>\n" for n in range(5))
        self.assertNotIn("icon-every-row", codes(f"<ul>\n{checkbox_rows}</ul>\n"))
        avatar_rows = "".join(f"  <li><Avatar /> Member {n}</li>\n" for n in range(5))
        self.assertNotIn("icon-every-row", codes(f"<ul>\n{avatar_rows}</ul>\n"))
        user_rows = "".join(f"  <li><UserCard /> Member {n}</li>\n" for n in range(5))
        self.assertNotIn("icon-every-row", codes(f"<ul>\n{user_rows}</ul>\n"))
        disabled_icon_rows = "".join(
            f'  <FeatureRow showIcon={{false}} title="Item {n}" />\n' for n in range(5)
        )
        self.assertNotIn("icon-every-row", codes(f"<div>\n{disabled_icon_rows}</div>\n"))


class CliTest(unittest.TestCase):
    def test_icon_mix_across_files(self):
        with tempfile.TemporaryDirectory() as d:
            root = pathlib.Path(d)
            (root / "a.tsx").write_text('import { Send } from "lucide-react";\n', encoding="utf-8")
            (root / "b.tsx").write_text('import { HomeIcon } from "@heroicons/react/24/solid";\n', encoding="utf-8")
            found = [f for f in sl.lint([d]) if f.code == "icon-mix"]
            self.assertEqual(len(found), 1)
            self.assertIn("lucide", found[0].message)

    def test_walk_skips_node_modules_and_json_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "src").mkdir()
            (root / "node_modules" / "lib").mkdir(parents=True)
            (root / "src" / "App.tsx").write_text("<button>Submit</button>\n", encoding="utf-8")
            (root / "src" / "notes.md").write_text("<button>Submit</button>\n", encoding="utf-8")
            (root / "node_modules" / "lib" / "x.js").write_text("<button>Submit</button>\n", encoding="utf-8")
            found = sl.lint([str(root)])
            self.assertEqual([pathlib.Path(f.path).name for f in found], ["App.tsx"])
            self.assertEqual(sl.main([str(root), "--format", "json"]), 1)
            (root / "src" / "App.tsx").write_text('<div className="z-[999]">Save changes</div>\n', encoding="utf-8")
            self.assertEqual(sl.main([str(root)]), 0)
            self.assertEqual(sl.main([str(root), "--strict"]), 1)

    def test_examples(self):
        self.assertEqual(sl.main([str(ROOT / "examples" / "after.html")]), 0)
        self.assertEqual(sl.main([str(ROOT / "examples" / "before.html")]), 1)


if __name__ == "__main__":
    unittest.main()
