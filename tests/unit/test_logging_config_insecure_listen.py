# SPDX-License-Identifier: Apache-2.0
import ast

import testtools

import bandit
from bandit.core import context
from bandit.plugins import logging_config_insecure_listen as plugin


class LoggingConfigListenTests(testtools.TestCase):
    def check_call(self, source, qualname="logging.config.listen"):
        call = ast.parse(source).body[0].value
        return plugin.logging_config_insecure_listen(
            context.Context({"call": call, "qualname": qualname})
        )

    def test_missing_verifier(self):
        self.assertIsNotNone(self.check_call("listen(9999)"))

    def test_explicit_none_verifier(self):
        result = self.check_call("listen(9999, verify=None)")
        self.assertIsNotNone(result)
        self.assertEqual(bandit.MEDIUM, result.severity)
        self.assertEqual(bandit.HIGH, result.confidence)

    def test_none_verifier_with_keyword_port(self):
        self.assertIsNotNone(
            self.check_call("listen(port=9999, verify=None)")
        )

    def test_named_verifier(self):
        self.assertIsNone(
            self.check_call("listen(9999, verify=verify_config)")
        )

    def test_attribute_verifier(self):
        self.assertIsNone(
            self.check_call("listen(9999, verify=config.verify)")
        )

    def test_unrelated_function(self):
        self.assertIsNone(
            self.check_call("listen(9999, verify=None)", "other.listen")
        )
