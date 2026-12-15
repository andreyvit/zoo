"""Run with: python3 -m unittest discover -s tests."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def write(root, name, text='custom'):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


class ScriptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='zoo scripts ')
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name) / 'project'
        self.project.mkdir()

    def install(self):
        subprocess.run(['bash', str(ROOT / 'install.sh'), str(self.project)],
                       check=True, capture_output=True, text=True)

    def assert_shared(self):
        claude = self.project / '.claude/skills'
        self.assertTrue(claude.is_symlink())
        self.assertEqual(claude.resolve(), (self.project / '.agents/skills').resolve())
        self.assertTrue((claude / 'zoo/SKILL.md').is_file())

    def test_fresh_install_and_repeat(self):
        self.assertFalse((ROOT / '.claude/agents').exists())
        self.assertFalse((ROOT / '.codex/agents').exists())
        self.install()
        self.assert_shared()
        self.assertFalse((self.project / '.claude/agents').exists())
        self.assertFalse((self.project / '.codex/agents').exists())
        write(self.project, '.agents/skills/zoo-retired/SKILL.md')
        write(self.project, '.codex/skills/zoo-retired/SKILL.md')
        write(self.project, '.claude/agents/zoo-retired.md')
        write(self.project, '.codex/agents/zoo-retired.toml')
        write(self.project, '.claude/agents/custom.md', 'keep claude agent')
        write(self.project, '.codex/agents/custom.toml', 'keep codex agent')
        write(self.project, '.agents/skills/custom/SKILL.md')
        self.install()
        self.assert_shared()
        self.assertFalse((self.project / '.agents/skills/zoo-retired').exists())
        self.assertFalse((self.project / '.codex/skills/zoo-retired').exists())
        self.assertFalse((self.project / '.claude/agents/zoo-retired.md').exists())
        self.assertFalse((self.project / '.codex/agents/zoo-retired.toml').exists())
        self.assertEqual((self.project / '.claude/agents/custom.md').read_text(), 'keep claude agent')
        self.assertEqual((self.project / '.codex/agents/custom.toml').read_text(), 'keep codex agent')
        self.assertEqual((self.project / '.claude/skills/custom/SKILL.md').read_text(), 'custom')

    def test_install_preserves_project_owned_skills(self):
        self.install()
        self.assertTrue((ROOT / 'optional-skills/linus/SKILL.md').is_file())
        self.assertTrue((self.project / '.agents/skills/zoo-init/references/writing-style.md').is_file())
        for name in ('terse', 'linus'):
            self.assertFalse((self.project / '.agents/skills' / name).exists())
            write(self.project, f'.agents/skills/{name}/SKILL.md', 'project voice')
        self.install()
        for name in ('terse', 'linus'):
            self.assertEqual((self.project / '.agents/skills' / name / 'SKILL.md').read_text(), 'project voice')

    def test_claude_only_moves_all_skills(self):
        write(self.project, '.claude/skills/custom/SKILL.md')
        write(self.project, '.claude/skills/.hidden', 'hidden')
        self.install()
        self.assert_shared()
        self.assertEqual((self.project / '.agents/skills/custom/SKILL.md').read_text(), 'custom')
        self.assertEqual((self.project / '.agents/skills/.hidden').read_text(), 'hidden')

    def test_agents_only(self):
        write(self.project, '.agents/skills/custom/SKILL.md')
        self.install()
        self.assert_shared()
        self.assertEqual((self.project / '.claude/skills/custom/SKILL.md').read_text(), 'custom')

    def test_identical_trees_merge_before_updating(self):
        for tree in ['.agents', '.claude']:
            write(self.project, tree + '/skills/zoo/SKILL.md', 'old zoo')
            write(self.project, tree + '/skills/custom/SKILL.md')
        self.install()
        self.assert_shared()
        self.assertEqual((self.project / '.agents/skills/custom/SKILL.md').read_text(), 'custom')

    def test_different_trees_stay_separate(self):
        for tree, content in [('.agents', 'agents custom'), ('.claude', 'claude custom')]:
            write(self.project, tree + '/skills/custom/SKILL.md', content)
            write(self.project, tree + '/skills/zoo-retired/SKILL.md')
        self.install()
        self.assertFalse((self.project / '.claude/skills').is_symlink())
        for tree, content in [('.agents', 'agents custom'), ('.claude', 'claude custom')]:
            self.assertEqual((self.project / tree / 'skills/custom/SKILL.md').read_text(), content)
            self.assertEqual((self.project / tree / 'skills/zoo/SKILL.md').read_text(),
                             (ROOT / 'skills/zoo/SKILL.md').read_text())
            self.assertFalse((self.project / tree / 'skills/zoo-retired').exists())

    def test_dangling_standard_link(self):
        (self.project / '.claude').mkdir()
        (self.project / '.claude/skills').symlink_to('../.agents/skills')
        self.install()
        self.assert_shared()

    def test_different_hidden_files_keep_trees_separate(self):
        write(self.project, '.agents/skills/.hidden', 'a')
        write(self.project, '.claude/skills/.hidden', 'b')
        self.install()
        self.assertFalse((self.project / '.claude/skills').is_symlink())
        self.assertEqual((self.project / '.claude/skills/.hidden').read_text(), 'b')

    def test_update_uses_only_shared_skills_and_skips_registered_agents(self):
        write(self.project, '.agents/skills/zoo/SKILL.md', 'shared')
        write(self.project, '.agents/skills/custom/SKILL.md', 'do not import')
        write(self.project, '.agents/skills/terse/SKILL.md', 'do not import')
        write(self.project, '.agents/skills/linus/SKILL.md', 'do not import')
        write(self.project, '.claude/skills/zoo/SKILL.md', 'wrong source')
        write(self.project, '.claude/agents/zoo-reviewer.md', 'claude agent')
        write(self.project, '.codex/agents/zoo-reviewer.toml', 'codex agent')
        write(self.project, '.claude/commands/review.md', 'claude command')
        for flags in [('codex',), ('claude',), ('codex', 'claude')]:
            with self.subTest(flags=flags):
                target = Path(self.temp.name) / '-'.join(flags)
                target.mkdir()
                shutil.copy2(ROOT / 'update.sh', target / 'update.sh')
                write(target, 'skills/zoo-retired/SKILL.md')
                write(target, 'skills/retained/SKILL.md')
                write(target, '.codex/skills/zoo-retired/SKILL.md')
                write(target, '.codex/agents/custom.toml', 'keep codex agent')
                write(target, '.claude/agents/custom.md', 'keep claude agent')
                subprocess.run(['bash', str(target / 'update.sh'), str(self.project), *flags],
                               check=True, capture_output=True, text=True)
                self.assertEqual((target / 'skills/zoo/SKILL.md').read_text(), 'shared')
                self.assertFalse((target / '.agents/skills').exists())
                self.assertFalse((target / '.claude/skills').exists())
                self.assertFalse((target / 'skills/zoo-retired').exists())
                self.assertFalse((target / 'skills/custom').exists())
                self.assertFalse((target / 'skills/terse').exists())
                self.assertFalse((target / 'skills/linus').exists())
                self.assertTrue((target / 'skills/retained/SKILL.md').exists())
                self.assertFalse((target / '.codex/agents/zoo-reviewer.toml').exists())
                self.assertFalse((target / '.claude/agents/zoo-reviewer.md').exists())
                self.assertEqual((target / '.codex/skills/zoo-retired').exists(), 'codex' not in flags)
                self.assertEqual((target / '.codex/agents/custom.toml').read_text(), 'keep codex agent')
                self.assertEqual((target / '.claude/agents/custom.md').read_text(), 'keep claude agent')
                if 'claude' in flags:
                    self.assertEqual((target / '.claude/commands/review.md').read_text(), 'claude command')
                else:
                    self.assertFalse((target / '.claude/commands').exists())

        # When source .claude exists without commands/, sync clears stale target commands.
        shutil.rmtree(self.project / '.claude/commands')
        target = Path(self.temp.name) / 'claude-no-commands'
        target.mkdir()
        shutil.copy2(ROOT / 'update.sh', target / 'update.sh')
        write(target, '.claude/commands/old.md', 'stale command')
        subprocess.run(['bash', str(target / 'update.sh'), str(self.project), 'claude'],
                       check=True, capture_output=True, text=True)
        self.assertFalse((target / '.claude/commands').exists())

    def test_update_allows_missing_harness_dirs_and_syncs_zoo(self):
        write(self.project, '.agents/skills/zoo/SKILL.md', 'shared')
        write(self.project, '.zoo/zoo.md', 'override')
        for flags in [('codex',), ('claude',), ('codex', 'claude', 'zoo')]:
            with self.subTest(flags=flags):
                target = Path(self.temp.name) / ('missing-' + '-'.join(flags))
                target.mkdir()
                shutil.copy2(ROOT / 'update.sh', target / 'update.sh')
                write(target, '.claude/commands/old.md', 'keep command')
                write(target, '.claude/agents/custom.md', 'keep')
                write(target, '.codex/agents/custom.toml', 'keep')
                subprocess.run(['bash', str(target / 'update.sh'), str(self.project), *flags],
                               check=True, capture_output=True, text=True)
                self.assertEqual((target / 'skills/zoo/SKILL.md').read_text(), 'shared')
                self.assertEqual((target / '.claude/commands/old.md').read_text(), 'keep command')
                self.assertEqual((target / '.claude/agents/custom.md').read_text(), 'keep')
                self.assertEqual((target / '.codex/agents/custom.toml').read_text(), 'keep')
                if 'zoo' in flags:
                    self.assertEqual((target / '.zoo/zoo.md').read_text(), 'override')

    def test_update_rejects_self_without_removing_skills(self):
        shutil.copy2(ROOT / 'update.sh', self.project / 'update.sh')
        write(self.project, 'skills/zoo/SKILL.md', 'keep')
        write(self.project, '.agents/skills/zoo/SKILL.md', 'local override')
        result = subprocess.run(['bash', str(self.project / 'update.sh'), str(self.project), 'claude'],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.project / 'skills/zoo/SKILL.md').read_text(), 'keep')
