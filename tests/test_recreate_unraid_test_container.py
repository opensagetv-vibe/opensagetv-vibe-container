import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest import mock


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "recreate-unraid-test-container.py"
SPEC = importlib.util.spec_from_file_location("recreate_unraid_test_container", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


def completed(stdout="", returncode=0):
    return subprocess.CompletedProcess([], returncode, stdout=stdout, stderr="")


class RecreateUnraidContainerTests(unittest.TestCase):
    def test_explicit_environment_restore_removes_only_test_override(self):
        source=['PUID=99','JAVAOPTS=-Dtest=true','OTHER=preserved']
        self.assertEqual(['PUID=99','OTHER=preserved'],MODULE.override_environment(source,[],['JAVAOPTS']))
        self.assertEqual('JAVAOPTS=-Dtest=true',source[1])
        self.assertEqual(source,MODULE.override_environment(source,[]))

    def test_environment_removal_rejects_invalid_or_ambiguous_names(self):
        with self.assertRaises(ValueError):MODULE.override_environment([],[],['BAD=NAME'])
        with self.assertRaises(ValueError):MODULE.override_environment([],['JAVAOPTS=new'],['JAVAOPTS'])

    def test_added_temporary_environment_roundtrips_to_absent(self):
        source=['PUID=99','OTHER=preserved']
        changed=MODULE.override_environment(source,['JAVAOPTS=-Dtest=true'])
        self.assertEqual(source,MODULE.override_environment(changed,[],['JAVAOPTS']))

    def test_stock_conversion_changes_only_appdata_and_drops_old_seeding_policy(self):
        original = ["/mnt/user:/unraid", "/mnt/user/appdata/old:/opt/sagetv:rw", "/mnt/user/media:/var/media"]
        revised = MODULE.stock_binds(original, "/mnt/user/appdata/new-stock")
        self.assertEqual([original[0], "/mnt/user/appdata/new-stock:/opt/sagetv:rw", original[2]], revised)
        self.assertEqual(original[1], "/mnt/user/appdata/old:/opt/sagetv:rw")
        with self.assertRaises(ValueError): MODULE.stock_binds(original, "/mnt/user/appdata/old")
        self.assertEqual(original, MODULE.stock_binds(original, "/mnt/user/appdata/old", reuse=True))
        with self.assertRaises(ValueError): MODULE.stock_binds([], "/mnt/user/appdata/new-stock")
        self.assertEqual(["PUID=99", "NVIDIA_DRIVER_CAPABILITIES=video"], MODULE.stock_environment([
            "PUID=99", "MCP_RESET_FROM_IMAGE=true", "XMLTV_ENABLED=true", "PATH=old", "NVIDIA_DRIVER_CAPABILITIES=video"]))

    def test_stopped_container_static_address_is_not_lost(self):
        container = {"NetworkSettings": {"Networks": {"br0": {"IPAddress": "", "IPAMConfig": {"IPv4Address": "192.0.2.20"}}}}}
        self.assertEqual(["192.0.2.20"], MODULE.configured_addresses(container))

    def test_stock_create_preserves_lan_media_and_unraid_without_privileged_core_labels(self):
        original = {
            "Config": {"Labels": {"net.unraid.docker.managed": "dockerman", "org.opensagetv.vibe.core.flavor": "vibe"}},
            "HostConfig": {"NetworkMode": "br0", "Privileged": True,
                           "Binds": ["/mnt/user/appdata/old:/opt/sagetv", "/mnt/user/media:/var/media"],
                           "Devices": [{"PathOnHost": "/dev/dri", "PathInContainer": "/dev/dri", "CgroupPermissions": "rwm"}]},
            "NetworkSettings": {"Networks": {"br0": {"IPAddress": "", "IPAMConfig": {"IPv4Address": "192.0.2.20"}}}},
        }
        command = MODULE.create_command(original, "test", "stock", "env", "/mnt/user/appdata/new")
        self.assertIn("192.0.2.20", command)
        self.assertIn("/mnt/user/appdata/new:/opt/sagetv", command)
        self.assertIn("/mnt/user/media:/var/media", command)
        self.assertIn("/dev/dri:/dev/dri:rwm", command)
        self.assertIn("net.unraid.docker.managed=dockerman", command)
        self.assertIn("--health-start-period", command)
        self.assertIn("15m", command)
        self.assertNotIn("--privileged", command)
        self.assertNotIn("org.opensagetv.vibe.core.flavor=vibe", command)

    def test_image_ownership_rejects_any_non_vibe_tag(self):
        self.assertTrue(
            MODULE.image_is_vibe_owned(
                {"RepoTags": ["sagetv-vibe-server-u26-gpu-j11:previous"]}
            )
        )
        self.assertTrue(MODULE.image_is_vibe_owned({"RepoTags": None}))
        self.assertFalse(
            MODULE.image_is_vibe_owned(
                {"RepoTags": ["sagetv-vibe-server-u26-gpu-j11:previous", "unrelated:latest"]}
            )
        )

    def test_zero_second_stability_gate_still_checks_health_and_ip(self):
        state = {
            "State": {"Running": True, "Health": {"Status": "healthy"}},
            "NetworkSettings": {"Networks": {"br0": {"IPAddress": "192.0.2.20"}}},
        }
        with mock.patch.object(MODULE, "inspect_container", return_value=state):
            self.assertIs(state, MODULE.wait_stably_healthy("vibe", "192.0.2.20", 0))

    def test_verified_cleanup_removes_only_exact_rollback_and_old_vibe_image(self):
        rollback = "sagetv-vibe-server-u26-gpu-j11-rollback-20260921-120000"
        inspections = {
            rollback: {"State": {"Running": False}},
            "sagetv-vibe-server-u26-gpu-j11": {"Image": "sha256:new"},
        }

        def fake_run(*args, **kwargs):
            if args[:4] == ("docker", "ps", "--all", "--filter"):
                return completed("")
            if args[:3] == ("docker", "image", "inspect"):
                return completed(json.dumps([{"RepoTags": ["sagetv-vibe-server-u26-gpu-j11:old"]}]))
            return completed()

        with mock.patch.object(MODULE, "inspect_container", side_effect=lambda name: inspections[name]), mock.patch.object(
            MODULE, "run", side_effect=fake_run
        ) as runner:
            MODULE.remove_verified_rollback(
                rollback, "sagetv-vibe-server-u26-gpu-j11", "sha256:old"
            )

        runner.assert_any_call("docker", "rm", rollback, capture=False)
        runner.assert_any_call("docker", "image", "rm", "sha256:old", capture=False)

    def test_cleanup_rejects_non_vibe_container_name(self):
        with self.assertRaisesRegex(RuntimeError, "non-Vibe rollback"):
            MODULE.remove_verified_rollback(
                "another-container-rollback-1",
                "sagetv-vibe-server-u26-gpu-j11",
                "sha256:old",
            )


if __name__ == "__main__":
    unittest.main()
