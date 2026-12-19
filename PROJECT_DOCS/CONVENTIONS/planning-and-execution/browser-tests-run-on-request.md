# Browser tests run on request

A test that drives a real browser runs only through its own runner target, `just test-browser`,
never through `just test`. No gate names `just test-browser`: not the checkpoint gate, not a
package's done-line, and not a run for a change to the code it covers. It runs only when the owner
asks for that run. Until `just test-browser` exists, no browser test is added, and a request to run
one surfaces the missing target.

A browser run takes minutes; run with every check, it would add those minutes to each one.
