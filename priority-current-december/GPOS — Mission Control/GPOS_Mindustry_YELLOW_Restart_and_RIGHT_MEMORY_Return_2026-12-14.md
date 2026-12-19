# GPOS TOOL006 — CROSS-CHAT return and YELLOW receipt restart qualification — 2026-12-14
Owner supplied other-chat RIGHT MEMORY result and requests continued YELLOW digestion. Existing Mindustry mission, no parallel machinery. Parent active catalog v21 stable libfile_4c02f85b3c0c8191973eb56a409e2cf3 backing file_000000009a7881f5adcb93a99d952962 128925 bytes; observed in fresh catalog this turn. Prior receipt SHA256 f58d85d59b2252e1ea75db6cf6833430bfaad6ac6aaffd4638dd0c7014a7e54d. Prior WRITE/UID receipt file_00000000357c81f5b3919e0c827bb18c; latest stage/HOLD receipt file_00000000215481f5a51fc5bf9d71d695 (read directly); TOOL005 READ receipt file_00000000adc081f5be90b6e1adf384b1.

## Owner-relayed retrieval report (not independently observed remote execution)
Report says actual catalog v21, byte count 128925, stable/backing IDs and SHA256 above match; v20 and candidate exact prefixes, two deltas once, zero writes; 23/23 archive manifest verified, 18/18 old lab historical not rerun. Report itself states previous answer was present; not fully blind fresh-chat test. Same-name copy libfile_582c7df97ac081918b0eee0a6ea78efa materialization refused in other session, previously accessible here; cause unknown, no deletion. Report timestamp 12:47:55 Toronto precedes 12:51 stage/HOLD receipt; that later work was not expected in its return. GPOS/DM agree GREEN bounded retrieval as reported, YELLOW blind transfer, ORANGE metadata and cross-session copy access. R014F stays OPEN.

## New local receiving work — receipt recovery, group 20 partial
Pinned existing evidence archive SHA256 d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24; 23 manifest entries freshly verified. Extracted original source and separate candidate. Reconstructed previous early-HOLD patch exactly (main.go SHA256 e702894e6aeb3eee56f6e87d08b34f33239f09b9cd1ee4e8bee6dca0eca198b6). Added small startup recovery in existing bench, not a dispatcher or DB. Read complete receipt/log pairs before listener; verify schema, job/request identity, allowed profile/state, file pairing, log hash, duplicate request IDs; populate existing jobs and used maps only after all pairs checked. No auto replay or repair. Actual candidate handler invoked via httptest: six new expected subtests PASS including one negative control. Newly constructed bench object invokes same startup recovery function; not real process restart or reboot. No child executed, no normal success-path regression, no previous suite rerun. Entire missing pair cannot be detected and request ID is accepted again (early HOLD, no child); no atomic pre-execution reservation, no exactly-once effects or multi-process concurrency proof, no authenticated receipt signature, no power-loss durability guarantee. No production changes or native deployment; original archived members byte-identical at end. GREEN bounded complete pair recovery and refusal on observed invalid evidence; YELLOW integration/real restart/normal-path regression; ORANGE lost pair and same-UID source identity. Next: recover existing DFR claim/intent mechanism before further candidate work; qualify durable pre-execution reservation and authorized source identity without new database. R4 candidate not installed, LAB19 RED, STOP-I unqualified, Owner HOLDs unchanged. A11 PARTIAL, A09 returned. No new Bones/XP. Marusya upload/readback must be verified separately.

## Reproduction
Extract original/ from pinned archive; verify SHA256SUMS; copy original to separate candidate. Apply diff to original main.go; add recovery.go and recovery_test.go below. In candidate/teenbench run `GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off go test -count=1 -v -run '^TestRestartReceiving$'`. Never target production. Go 1.23.2 linux/amd64.

main.go SHA256 5430aa13d4e763386b39164b2646eb0a5f40429c3f1f4da14c8bea88fb7272bc

recovery.go SHA256 61580c3069a24da92fa3dcacb905ab5d4989c7f49bda513bcf8020a1458c03fd

recovery_test.go SHA256 a91924f8337255e58a2b03856d118761f46a71311d5f86e8e26ea6864aa7a675

### main.go patch (includes prior early HOLD fix)
```diff
--- a/main.go
+++ b/main.go
@@ -253,13 +253,15 @@
 	if err != nil {
 		rec.Detail = "TEMP_WORKSPACE_FAIL"
 		rec.FinishedUTC = time.Now().UTC().Format(time.RFC3339Nano)
-		return rec
+		rec.LogSHA256 = digest(nil)
+		return b.persistReceipt(rec, "")
 	}
 	defer os.RemoveAll(work)
 	if err = b.stage(work, selectedPins); err != nil {
 		rec.Detail = err.Error()
 		rec.FinishedUTC = time.Now().UTC().Format(time.RFC3339Nano)
-		return rec
+		rec.LogSHA256 = digest(nil)
+		return b.persistReceipt(rec, "")
 	}
 	ctx, cancel := context.WithTimeout(context.Background(), 40*time.Second)
 	defer cancel()
@@ -301,6 +303,10 @@
 		}
 	}
 	rec.FinishedUTC = time.Now().UTC().Format(time.RFC3339Nano)
+	return b.persistReceipt(rec, s)
+}
+
+func (b *bench) persistReceipt(rec receipt, s string) receipt {
 	// Preserve run logs and receipt without overwriting existing evidence.
 	if err := os.MkdirAll(b.receiptRoot, 0700); err != nil {
 		rec.State = "HOLD"
@@ -349,6 +355,7 @@
 		log.Fatal("HOLD: GPOS_TEEN_BENCH_TOKEN must be 32+ characters, ephemeral only")
 	}
 	b := &bench{token: token, fixtureRoot: *fixture, receiptRoot: *receipts, used: map[string]bool{}, jobs: map[string]receipt{}}
+	if err := b.restoreReceipts(); err != nil { log.Fatal("HOLD: RECEIPT_RECOVERY: ", err) }
 	// Source is checked at job time; no unpinned executable path can be supplied through API.
 	listener, err := net.Listen("tcp", *listen)
 	if err != nil {
```

### recovery.go
```go
package main

import (
	"encoding/json"
	"fmt"
	"os"
	"path/filepath"
	"strings"
)

// Startup only: restore complete receipt/log pairs; never run a job or repair files.
// A missing directory is a fresh bench; lost/deleted receipts cannot be detected here.
func (b *bench) restoreReceipts() error {
	entries, err := os.ReadDir(b.receiptRoot)
	if os.IsNotExist(err) {
		return nil
	}
	if err != nil {
		return err
	}
	jobs := map[string]receipt{}
	used := map[string]bool{}
	names := map[string]bool{}
	for _, e := range entries {
		if !e.Type().IsRegular() {
			return fmt.Errorf("RECEIPT_NONREGULAR: %s", e.Name())
		}
		n := e.Name()
		ext := filepath.Ext(n)
		id := strings.TrimSuffix(n, ext)
		if (ext != ".json" && ext != ".log") || !strings.HasPrefix(id, "teen_") || !idPattern.MatchString(id) {
			return fmt.Errorf("RECEIPT_UNKNOWN: %s", n)
		}
		names[n] = true
	}
	for n := range names {
		id := strings.TrimSuffix(n, filepath.Ext(n))
		if !names[id+".json"] || !names[id+".log"] {
			return fmt.Errorf("RECEIPT_INCOMPLETE: %s", id)
		}
		if !strings.HasSuffix(n, ".json") {
			continue
		}
		path := filepath.Join(b.receiptRoot, n)
		info, e := os.Stat(path)
		if e != nil || info.Size() > 1024*1024 {
			return fmt.Errorf("RECEIPT_SIZE: %s", id)
		}
		raw, e := os.ReadFile(path)
		if e != nil {
			return e
		}
		var r receipt
		if e = json.Unmarshal(raw, &r); e != nil {
			return e
		}
		if r.Schema != "gpos.donkey.disposable_teen.local_bench/1" || r.JobID != id || !idPattern.MatchString(r.RequestID) || (r.State != "HOLD" && r.State != "PASS" && r.State != "FAIL") || (r.Profile != profile && r.Profile != sharkProfile && r.Profile != memoryProfile) {
			return fmt.Errorf("RECEIPT_IDENTITY: %s", id)
		}
		if used[r.RequestID] {
			return fmt.Errorf("RECEIPT_DUPLICATE_REQUEST: %s", r.RequestID)
		}
		lp := filepath.Join(b.receiptRoot, id+".log")
		info, e = os.Stat(lp)
		if e != nil || info.Size() > maxLog {
			return fmt.Errorf("LOG_SIZE: %s", id)
		}
		log, e := os.ReadFile(lp)
		if e != nil {
			return e
		}
		if digest(log) != r.LogSHA256 {
			return fmt.Errorf("LOG_HASH_MISMATCH: %s", id)
		}
		r.LogFile = lp
		r.ReceiptFile = path
		jobs[id] = r
		used[r.RequestID] = true
	}
	b.jobs = jobs
	b.used = used
	return nil
}
```

### recovery_test.go
```go
package main

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func recoveryBench(root string) *bench {
	return &bench{token: strings.Repeat("t", 32), fixtureRoot: filepath.Join(root, "missing"), receiptRoot: root, used: map[string]bool{}, jobs: map[string]receipt{}}
}
func callRecovery(b *bench, method, path, body string) *httptest.ResponseRecorder {
	r := httptest.NewRequest(method, path, strings.NewReader(body))
	r.Header.Set("Authorization", "Bearer "+b.token)
	w := httptest.NewRecorder()
	b.ServeHTTP(w, r)
	return w
}
func holdFixture(t *testing.T) (string, receipt) {
	t.Helper()
	root := t.TempDir()
	b := recoveryBench(root)
	w := callRecovery(b, http.MethodPost, "/v1/jobs", `{"request_id":"restart001","profile":"`+memoryProfile+`"}`)
	var r receipt
	if e := json.Unmarshal(w.Body.Bytes(), &r); e != nil || r.State != "HOLD" || r.ExitCode != -1 || r.ReceiptFile == "" {
		t.Fatalf("fixture %s %v", w.Body.String(), e)
	}
	return root, r
}
func TestRestartReceiving(t *testing.T) {
	t.Run("restore_actual_hold_and_refuse_duplicate", func(t *testing.T) {
		root, r := holdFixture(t)
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e != nil {
			t.Fatal(e)
		}
		w := callRecovery(b, http.MethodGet, "/v1/jobs/"+r.JobID, "")
		var got receipt
		if e := json.Unmarshal(w.Body.Bytes(), &got); e != nil || w.Code != 200 || got.JobID != r.JobID || got.Detail != r.Detail || got.State != "HOLD" {
			t.Fatal(w.Body.String())
		}
		w = callRecovery(b, http.MethodPost, "/v1/jobs", `{"request_id":"restart001","profile":"`+memoryProfile+`"}`)
		if w.Code != 409 || !strings.Contains(w.Body.String(), "DUPLICATE_REQUEST_ID") {
			t.Fatal(w.Body.String())
		}
		es, _ := os.ReadDir(root)
		if len(es) != 2 {
			t.Fatal("new files created")
		}
	})
	t.Run("orphan_log_fails_closed", func(t *testing.T) {
		root, r := holdFixture(t)
		os.Remove(r.ReceiptFile)
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e == nil || !strings.Contains(e.Error(), "INCOMPLETE") || len(b.jobs) != 0 {
			t.Fatalf("%v", e)
		}
	})
	t.Run("corrupt_log_fails_closed", func(t *testing.T) {
		root, r := holdFixture(t)
		os.WriteFile(r.LogFile, []byte("changed"), 0600)
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e == nil || !strings.Contains(e.Error(), "HASH_MISMATCH") || len(b.jobs) != 0 {
			t.Fatalf("%v", e)
		}
	})
	t.Run("duplicate_request_receipts_fail_closed", func(t *testing.T) {
		root, r := holdFixture(t)
		r.JobID = uniqueID()
		r.ReceiptFile = filepath.Join(root, r.JobID+".json")
		r.LogFile = filepath.Join(root, r.JobID+".log")
		data, _ := json.Marshal(r)
		if e := writeNew(r.ReceiptFile, data); e != nil {
			t.Fatal(e)
		}
		if e := writeNew(r.LogFile, nil); e != nil {
			t.Fatal(e)
		}
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e == nil || !strings.Contains(e.Error(), "DUPLICATE_REQUEST") || len(b.jobs) != 0 {
			t.Fatalf("%v", e)
		}
	})
	t.Run("wrong_job_identity_fails_closed", func(t *testing.T) {
		root, r := holdFixture(t)
		r.JobID = uniqueID()
		data, _ := json.Marshal(r)
		os.WriteFile(r.ReceiptFile, data, 0600)
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e == nil || !strings.Contains(e.Error(), "IDENTITY") || len(b.jobs) != 0 {
			t.Fatalf("%v", e)
		}
	})
	t.Run("complete_loss_is_not_detectable_negative_control", func(t *testing.T) {
		root, r := holdFixture(t)
		os.Remove(r.ReceiptFile)
		os.Remove(r.LogFile)
		b := recoveryBench(root)
		if e := b.restoreReceipts(); e != nil {
			t.Fatal(e)
		}
		w := callRecovery(b, http.MethodPost, "/v1/jobs", `{"request_id":"restart001","profile":"`+memoryProfile+`"}`)
		if w.Code != 200 || !strings.Contains(w.Body.String(), "HOLD") {
			t.Fatal(w.Body.String())
		}
	})
}
```

### Actual test output
```text
=== RUN   TestRestartReceiving
=== RUN   TestRestartReceiving/restore_actual_hold_and_refuse_duplicate
=== RUN   TestRestartReceiving/orphan_log_fails_closed
=== RUN   TestRestartReceiving/corrupt_log_fails_closed
=== RUN   TestRestartReceiving/duplicate_request_receipts_fail_closed
=== RUN   TestRestartReceiving/wrong_job_identity_fails_closed
=== RUN   TestRestartReceiving/complete_loss_is_not_detectable_negative_control
--- PASS: TestRestartReceiving (0.05s)
    --- PASS: TestRestartReceiving/restore_actual_hold_and_refuse_duplicate (0.00s)
    --- PASS: TestRestartReceiving/orphan_log_fails_closed (0.00s)
    --- PASS: TestRestartReceiving/corrupt_log_fails_closed (0.01s)
    --- PASS: TestRestartReceiving/duplicate_request_receipts_fail_closed (0.01s)
    --- PASS: TestRestartReceiving/wrong_job_identity_fails_closed (0.01s)
    --- PASS: TestRestartReceiving/complete_loss_is_not_detectable_negative_control (0.01s)
PASS
ok  	gpos.local/disposable-teen-candidate	0.056s
```
