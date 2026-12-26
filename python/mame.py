
import subprocess


def run(*args):

	# env = {'DYLD_FALLBACK_FRAMEWORK_PATH': '../embedded'}
	path = "../embedded/mame64"
	# path = "../mame/mame-x64"

	try:
		st = subprocess.run([path, *args], capture_output=True, text=True, check=True)

	except Exception as e:
		print('command:')
		print(' '.join(e.cmd));
		print()
		print('stderr:')
		print(e.stderr)
		exit(1)

	#if st.returncode != 0:
	#	print("mame error: {}".format(m))
	#	exit(1)

	return st.stdout
