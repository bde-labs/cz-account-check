import subprocess
import unittest


class AccountTests(unittest.TestCase):
    def run_command(self, args, data=b"", module="cz_account_check", columns=None):
        env = {"PYTHONDONTWRITEBYTECODE": "1"}
        if columns is not None:
            env["COLUMNS"] = columns
        return subprocess.run(["python3", "-B", "-m", module] + args, input=data,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env)

    def check_verdict(self, args, expected, data=b"", module="cz_account_check"):
        result = self.run_command(args, data, module)
        if expected.startswith("!"):
            output = ("error " + expected[1:] + "\n").encode()
            code = 1
        else:
            output = ("cz-account-check " + expected + "\n").encode()
            code = 0
        self.assertEqual((result.returncode, result.stdout, result.stderr), (code, output, b""))

    def check_usage(self, args, code=2, columns=None):
        result = self.run_command(args, columns=columns)
        usage = b"usage: cz-account-check <file>\n"
        self.assertEqual((result.returncode, result.stdout, result.stderr),
                         (code, usage if code == 0 else b"", usage if code == 2 else b""))

    def test_19(self):
        self.check_verdict(["-"], '19', b'19\n')

    def test_19_no_lf(self):
        self.check_verdict(["-"], '19', b'19')

    def test_0000000019(self):
        self.check_verdict(["-"], '0000000019', b'0000000019\n')

    def test_27(self):
        self.check_verdict(["-"], '27', b'27\n')

    def test_182(self):
        self.check_verdict(["-"], '182', b'182\n')

    def test_1000000005(self):
        self.check_verdict(["-"], '1000000005', b'1000000005\n')

    def test_000019_19(self):
        self.check_verdict(["-"], '000019-19', b'000019-19\n')

    def test_000000_19(self):
        self.check_verdict(["-"], '000000-19', b'000000-19\n')

    def test_0_19(self):
        self.check_verdict(["-"], '0-19', b'0-19\n')

    def test_19_19(self):
        self.check_verdict(["-"], '19-19', b'19-19\n')

    def test_29_bad_check(self):
        self.check_verdict(["-"], '!bad-check', b'29\n')

    def test_000019_29_bad_check(self):
        self.check_verdict(["-"], '!bad-check', b'000019-29\n')

    def test_000020_19_bad_prefix(self):
        self.check_verdict(["-"], '!bad-prefix', b'000020-19\n')

    def test_1_19_bad_prefix(self):
        self.check_verdict(["-"], '!bad-prefix', b'1-19\n')

    def test_000020_0_bad_prefix(self):
        self.check_verdict(["-"], '!bad-prefix', b'000020-0\n')

    def test_000020_29_bad_prefix(self):
        self.check_verdict(["-"], '!bad-prefix', b'000020-29\n')

    def test_0_zero_account(self):
        self.check_verdict(["-"], '!zero-account', b'0\n')

    def test_00_zero_account(self):
        self.check_verdict(["-"], '!zero-account', b'00\n')

    def test_ten_zeros_zero_account(self):
        self.check_verdict(["-"], '!zero-account', b'0000000000\n')

    def test_000000_0_zero_account(self):
        self.check_verdict(["-"], '!zero-account', b'000000-0\n')

    def test_000019_0_zero_account(self):
        self.check_verdict(["-"], '!zero-account', b'000019-0\n')

    def test_letter_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'12a\n')

    def test_space_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19 \n')

    def test_slash_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19/0100\n')

    def test_plus_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'+19\n')

    def test_nul_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19\x00\n')

    def test_non_ascii_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19\xd9\xa1\n')

    def test_bad_char_before_length(self):
        self.check_verdict(["-"], '!bad-char', b'1234567890A\n')

    def test_empty_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'')

    def test_lone_lf_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'\n')

    def test_lone_hyphen_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'-\n')

    def test_trailing_hyphen_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'1-\n')

    def test_leading_hyphen_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'-1\n')

    def test_two_hyphens_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'1-2-3\n')

    def test_prefix_seven_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'1234567-19\n')

    def test_account_eleven_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'19-12345678901\n')

    def test_eleven_digits_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'12345678901\n')

    def test_65_ones_too_large(self):
        self.check_verdict(["-"], '!too-large', b'11111111111111111111111111111111111111111111111111111111111111111')

    def test_65_ff_too_large(self):
        self.check_verdict(["-"], '!too-large', b'\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff\xff')

    def test_64_ones_bad_length(self):
        self.check_verdict(["-"], '!bad-length', b'1111111111111111111111111111111111111111111111111111111111111111')

    def test_crlf_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19\r\n')

    def test_two_lfs_bad_char(self):
        self.check_verdict(["-"], '!bad-char', b'19\n\n')

    def test_stdin_dash_19(self):
        self.check_verdict(["-"], '19', b'19\n')

    def test_digits_1_through_9_bad_check(self):
        for digit in b"123456789":
            with self.subTest(digit=digit):
                self.check_verdict(["-"], "!bad-check", bytes([digit]) + b"\n")

    def test_missing_unreadable(self):
        self.check_verdict(['samples/no-such-file.txt'], '!unreadable')

    def test_directory_unreadable(self):
        self.check_verdict(['samples'], '!unreadable')

    def test_module_package(self):
        self.check_verdict(['samples/clean.txt'], '19')

    def test_module_cli(self):
        self.check_verdict(['samples/clean.txt'], '19', module="cz_account_check.cli")

    def test_sample_clean(self):
        self.check_verdict(['samples/clean.txt'], '19')

    def test_sample_bad_check(self):
        self.check_verdict(['samples/bad-check.txt'], '!bad-check')

    def test_sample_prefixed(self):
        self.check_verdict(['samples/prefixed.txt'], '000019-19')

    def test_sample_zero(self):
        self.check_verdict(['samples/zero.txt'], '!zero-account')

    def test_sample_bad_prefix(self):
        self.check_verdict(['samples/bad-prefix.txt'], '!bad-prefix')

    def test_help_h(self):
        self.check_usage(['-h'], 0)

    def test_help_long(self):
        self.check_usage(['--help'], 0)

    def test_help_plus_file_usage(self):
        self.check_usage(['--help', 'samples/clean.txt'], 2)

    def test_no_args_usage(self):
        self.check_usage([], 2)

    def test_two_files_usage(self):
        self.check_usage(['samples/clean.txt', 'samples/zero.txt'], 2)

    def test_flag_usage(self):
        self.check_usage(['-x'], 2)

    def test_newline_arg_usage(self):
        self.check_usage(['bad\narg'], 2)

    def test_columns_40_80_0(self):
        for columns in ("40", "80", "0"):
            with self.subTest(columns=columns):
                self.check_usage(["--help"], 0, columns)

    def test_verdict_stderr_empty(self):
        for path, expected in (("samples/clean.txt", "19"),
                               ("samples/bad-check.txt", "!bad-check")):
            with self.subTest(path=path):
                self.check_verdict([path], expected)
