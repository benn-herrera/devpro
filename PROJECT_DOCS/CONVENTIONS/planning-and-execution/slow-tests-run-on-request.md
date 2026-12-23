# Slow tests run on request

A test that drives a real browser, or that waits out a time limit of the host harness it runs
under, runs only through a runner target of its own, never through `just test`. A browser test
runs through `just test-browser`. A test that waits out a harness's limit carries the pytest
marker `slow`, which `pyproject.toml`'s `addopts` deselects from every other run, and runs
through `just test-slow`. No gate names either target: not the checkpoint gate, not a package's
done-line, and not a run for a change to the code the test covers. Each runs only when the owner
asks for that run. Until `just test-browser` exists, no browser test is added, and a request to run
one surfaces the missing target.

A browser run takes minutes, and a harness's time limit tens of seconds; run with every check,
either would add that time to each one.
