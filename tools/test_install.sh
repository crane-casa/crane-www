#!/bin/sh
# Tests the two installer entry points the site serves, install and install-nightly:
#
#   sh tools/test_install.sh
#
# Each one downloads Crane's current installer from the crane repository and runs it. A fake curl on PATH stands
# in for the network: it records the URL it was asked for and writes a stub installer that prints its arguments
# and exits with FAKE_STATUS. Nothing is downloaded and nothing is installed.

set -u
root=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d "${TMPDIR:-/tmp}/crane-www-install-test.XXXXXX")
trap 'rm -rf "$work"' EXIT
mkdir "$work/bin" "$work/tmp"

cat >"$work/bin/curl" <<'EOF'
#!/bin/sh
out="" url=""
while [ $# -gt 0 ]; do
	case $1 in
	-o) out=$2; shift ;;
	-*) ;;
	*) url=$1 ;;
	esac
	shift
done
echo "$url" >>"$FAKE_LOG"
[ -n "${FAKE_CURL_FAIL:-}" ] && exit 22
stub='#!/bin/sh
echo "args:$*"
exit ${FAKE_STATUS:-0}'
if [ -n "$out" ]; then printf '%s\n' "$stub" >"$out"; else printf '%s\n' "$stub"; fi
EOF
chmod +x "$work/bin/curl"

PATH="$work/bin:$PATH" FAKE_LOG="$work/curl.log" TMPDIR="$work/tmp"
export PATH FAKE_LOG TMPDIR
real_installer=https://raw.githubusercontent.com/crane-casa/crane/main/install
failures=0

check() { # name, expected, actual
	if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1"; echo "     expected: $2"; echo "     actual:   $3"; failures=$((failures + 1)); fi
}

run() { # shell, file, args... : pipes the file into the shell the way the one-liner does
	sh_=$1 file=$2; shift 2
	: >"$FAKE_LOG"
	out=$("$sh_" -s -- "$@" <"$root/$file" 2>"$work/err"); status=$?
}

for shell in bash sh; do
	run "$shell" install
	check "$shell: install runs the installer with no arguments" "args:" "$out"
	check "$shell: install exits 0" 0 "$status"
	check "$shell: install downloads the current installer from main" "$real_installer" "$(cat "$FAKE_LOG")"

	run "$shell" install --uninstall --cli
	check "$shell: install passes options through" "args:--uninstall --cli" "$out"

	run "$shell" install-nightly
	check "$shell: install-nightly chooses the nightly channel" "args:--channel nightly" "$out"
	check "$shell: install-nightly downloads the same installer" "$real_installer" "$(cat "$FAKE_LOG")"

	run "$shell" install-nightly --lib
	check "$shell: install-nightly passes options through" "args:--channel nightly --lib" "$out"

	export FAKE_STATUS=3; run "$shell" install; unset FAKE_STATUS
	check "$shell: the installer's exit status comes back" 3 "$status"

	export FAKE_CURL_FAIL=1; run "$shell" install; unset FAKE_CURL_FAIL
	check "$shell: a failed download fails" 1 "$status"
	check "$shell: a failed download runs nothing" "" "$out"
	case $(cat "$work/err") in *"could not download"*) said=yes ;; *) said=no ;; esac
	check "$shell: a failed download says so" yes "$said"
done

check "no temporary file is left behind" "" "$(ls -A "$work/tmp")"

[ "$failures" -eq 0 ] && echo "all passed" || { echo "$failures failed"; exit 1; }
