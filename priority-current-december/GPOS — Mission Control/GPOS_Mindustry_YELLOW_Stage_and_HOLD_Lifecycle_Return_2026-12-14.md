# GPOS — Mindustry YELLOW stage and HOLD lifecycle return — 2026-12-14
Owner: «Я дам команду в новый чат, а ты давай кушай жёлтые». Existing TOOL006 Mindustry parent v21, file_000000009a7881f5adcb93a99d952962, stable libfile_4c02f85b3c0c8191973eb56a409e2cf3, 128925 B SHA256 f58d85d59b2252e1ea75db6cf6833430bfaad6ac6aaffd4638dd0c7014a7e54d. Parent and other CURRENT files not rewritten; one receiving receipt only, not competing CURRENT. Latest write/UID receipt file_00000000357c81f5b3919e0c827bb18c; TOOL005 READ qualification file_00000000adc081f5be90b6e1adf384b1. Existing 24-group review ZIP file_0000000004c481f59800dec8df50da5f read, no new inventory/authority. Actual fresh-chat acceptance is Owner-run elsewhere, not claimed here. DAD001, Gadget, POIROT, TOOL005, Marusya, Hermes, existing Donkey/Disposable Teen. R4 candidate not installed; R014F OPEN; STOP-I unqualified; LAB19 RED; prior HOLDs intact.

## Recovered source and new bounded evidence
Exact existing Memory Lifecycle evidence ZIP file_000000004b9c81f5a13fcc4eea8cc3bc, SHA256 d90851b02d861ea5e829eb0344e11948327ad305ad0ede9298fae7f942587a24; all 23 SHA256SUMS members matched. Original recovered Go module (go1.23.2 Linux amd64) compiled offline with GOPROXY=off, GOSUMDB=off, GOTOOLCHAIN=local. Original main.go SHA256 d95692a3a39da660924afff75c447d1920bcdab8fc4ce226ae91aca9e164ce88, original memorypins.go SHA256 1352e6ced6ae505d9fc76fa08305720593e329f9ecaca6359204edfed43641ef. 16 archived original source members verified byte-identical at end; assistant-authored Go _test files are additions only. Actual original stage and ServeHTTP invoked in local tests; no listening server, no child test execution, no old 54-check suite, no actual worker deployment, no DB changes or network access. New 10 subtests stage/refusal plus 4 lifecycle subtests, 14 expected observations. Exact 8 staged files mode 0600, source change after stage leaves snapshot unchanged but next staging refuses; missing dependency, leaf symlink, extra module and inappropriate request rejected or excluded. No authentication inference beyond tested local request handler. Same UID can change staged file (negative control). Actual stage failure HTTP200 body HOLD, exit -1; GET returns in-memory receipt; receipt directory empty; repeat in same instance denied, newly constructed instance using same receipt directory forgets prior HOLD and accepts same request ID, again HOLD with no child. New instance is restart simulation at object level, not real host reboot or successful-job duplicate-effect test. Missing source tests do not run FIX01/FIX02. Host interpreter lookup via PATH and same UID remain limitations. Existing Disposable Teen plugin is historical/offline, not activated.

## Candidate repair, no installed change
Minimal patch extracts existing persistence tail to persistReceipt and calls it on both early failure paths, with SHA256(empty child log); preserved HOLD, exit -1, zero tests. Candidate main.go SHA256 e702894e6aeb3eee56f6e87d08b34f33239f09b9cd1ee4e8bee6dca0eca198b6. New 3/3 same-author subtests: actual missing-source stage HOLD stored/read back (empty log); failure to create receipt directory visible; existing log collision does not overwrite. First patch script asserted incorrect newline shape, candidate test build failed (recorded below); corrected script and successful final run. No previous test suite repeated, normal success path not regression-tested beyond compilation, temp workspace failure path not fault-injected. Two-file receipt/log write not atomic; disk failures, durable restart reconciliation and request idempotence remain open. No automatic replay or broad authority. No native integration, no change to original binaries/source. GREEN local evidence for existing stage/source closure and bounded early HOLD persistence method; candidate YELLOW for integration, normal-path regression, process restart recovery and privileged writer identity; ORANGE same UID modification and non-durable request map. This addresses portions of groups 13 and 20 (and 8 return custody) without claiming entire groups cleared.

## Mindustry donor continuation (source inspection only)
Anuken/Mindustry immutable commit 17012d61d9e4c3cbd9820d87e81c24495486ac53. ModClassLoader.java blob 7cf8fc70925879b03841a0d4104e8a9c33758e4c, lines26–55: child registration, ordered fallback, ThreadLocal recursion guard reset in finally. No unload/authorization guarantee inferred; do not adopt first-success search for protected GPOS executors. ContentParser.java blob 144b2d22fe53400c40975afca65dc0553a949e16 lines964–978 captures content/mod/file in delayed read closure and validates nulls; 996–1013 wraps errors, executes reads and postreads, clears queues/context; 1061–1076 records error origin; 1363–1369 preserves postread identity. Reuse existing DFR/GENESIS/Gadget distinction: stage, resolve, validate, record error, clear transient context, then admit. Reject permissive unknown field or child fallback as security policy. Source-only, Java not run, GPL code not copied; no actual loader lifecycle integration. Next bounded useful work: restart receipt/currentness and request-fence receiving in existing machinery; independent source identity enforcement; then distinct remaining lifecycle groups. GPOS/DM agree: GREEN scoped proof, YELLOW candidate, ORANGE residual, no new Bones/XP. Marusya receipt readback separate, Jerry distinguishes same filename vs actual execution and early refusal vs effect.

## Reproduce
Extract original/ from pinned ZIP after verifying SHA256SUMS. In original/teenbench add the first test below, run `GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off go test -count=1 -v -run '^TestReceivingStage$|^TestReceivingRequestRefusals$'`, then `... -run '^TestReceivingFailedStageLifecycle$'`. Make a separate copy of original, apply the main.go patch, add both tests, run `... -run '^TestCandidateEarlyHold$'`. Do not run on live worker. Original first test run occurred before lifecycle test was appended, no count overlap.

### New original-source test
```go
package main

import (
 "bytes"
 "encoding/json"
 "net/http"
 "net/http/httptest"
 "os"
 "path/filepath"
 "strings"
 "testing"
)

// New isolated receiving checks against the actual recovered stage and request handler.
// Does not launch a bench server, run the previous suite, or touch a production DB.
func fixture(t *testing.T) string {
 t.Helper()
 root := t.TempDir()
 for rel, pin := range memoryPinnedFiles {
  src := filepath.Join("..", "fixtures", rel)
  b, err := os.ReadFile(src); if err != nil || digest(b)!=pin { t.Fatalf("original pin %s: %v",rel,err) }
  dst:=filepath.Join(root,rel); if err=os.MkdirAll(filepath.Dir(dst),0700);err!=nil {t.Fatal(err)}
  if err=os.WriteFile(dst,b,0600);err!=nil {t.Fatal(err)}
 }
 return root
}
const adapterRel = "GPOS_Teen_LAB09_FIX02/gpos_learning/adapter.py"
func TestReceivingStage(t *testing.T) {
 t.Run("exact_closure_and_modes",func(t *testing.T){
  root:=fixture(t); work:=t.TempDir(); b:=bench{fixtureRoot:root}
  if err:=b.stage(work,memoryPinnedFiles);err!=nil {t.Fatal(err)}
  count:=0; err:=filepath.Walk(work,func(p string,i os.FileInfo,e error)error{if e!=nil{return e};if i.IsDir(){return nil};count++;rel,_:=filepath.Rel(work,p);pin,ok:=memoryPinnedFiles[rel];d,e:=os.ReadFile(p);if e!=nil||!ok||digest(d)!=pin||i.Mode().Perm()!=0600 {t.Fatalf("unexpected staged member: %s",rel)};return nil});if err!=nil||count!=8 {t.Fatalf("count=%d err=%v",count,err)}
 })
 t.Run("source_change_after_stage_cannot_change_staged_bytes",func(t *testing.T){
  root:=fixture(t);work:=t.TempDir();b:=bench{fixtureRoot:root};if err:=b.stage(work,memoryPinnedFiles);err!=nil {t.Fatal(err)}
  if err:=os.WriteFile(filepath.Join(root,adapterRel),[]byte("changed"),0600);err!=nil{t.Fatal(err)}
  d,err:=os.ReadFile(filepath.Join(work,adapterRel));if err!=nil||digest(d)!=memoryPinnedFiles[adapterRel]{t.Fatal("staged snapshot changed")}
  if err=b.stage(t.TempDir(),memoryPinnedFiles);err==nil||!strings.Contains(err.Error(),"SOURCE_HASH_MISMATCH"){t.Fatalf("changed source accepted: %v",err)}
 })
 t.Run("missing_dependency",func(t *testing.T){root:=fixture(t);if err:=os.Remove(filepath.Join(root,adapterRel));err!=nil{t.Fatal(err)};b:=bench{fixtureRoot:root};if err:=b.stage(t.TempDir(),memoryPinnedFiles);err==nil||!strings.Contains(err.Error(),"MISSING_PINNED_SOURCE"){t.Fatalf("missing dependency: %v",err)}})
 t.Run("extra_module_not_staged",func(t *testing.T){root:=fixture(t);rel:="GPOS_Teen_LAB09_FIX02/gpos_learning/extra.py";if err:=os.WriteFile(filepath.Join(root,rel),[]byte("# unadmitted"),0600);err!=nil{t.Fatal(err)};b:=bench{fixtureRoot:root};work:=t.TempDir();if err:=b.stage(work,memoryPinnedFiles);err!=nil{t.Fatal(err)};if _,err:=os.Stat(filepath.Join(work,rel));!os.IsNotExist(err){t.Fatalf("extra staged: %v",err)}})
 t.Run("symlink_leaf_refused_even_if_bytes_match",func(t *testing.T){root:=fixture(t);p:=filepath.Join(root,adapterRel);q:=p+".saved";if err:=os.Rename(p,q);err!=nil{t.Fatal(err)};if err:=os.Symlink(q,p);err!=nil{t.Fatal(err)};b:=bench{fixtureRoot:root};if err:=b.stage(t.TempDir(),memoryPinnedFiles);err==nil||!strings.Contains(err.Error(),"SOURCE_NOT_REGULAR"){t.Fatalf("symlink: %v",err)}})
 t.Run("same_uid_can_change_staged_source_negative_control",func(t *testing.T){root:=fixture(t);work:=t.TempDir();b:=bench{fixtureRoot:root};if err:=b.stage(work,memoryPinnedFiles);err!=nil{t.Fatal(err)};p:=filepath.Join(work,adapterRel);if err:=os.WriteFile(p,[]byte("# changed by same uid"),0600);err!=nil{t.Fatal(err)};d,err:=os.ReadFile(p);if err!=nil||digest(d)==memoryPinnedFiles[adapterRel]{t.Fatal("expected writable same-UID boundary not observed")}})
}
func TestReceivingRequestRefusals(t *testing.T){
 const token="disposable-local-test-token-32-characters"
 cases:=[]struct{name,body,auth,reason string;code int}{
  {"missing_auth",`{"request_id":"lab001","profile":"lab09-external-capture-exact-scope-fix02-unittest"}`,"","AUSWEISE_BAD_OR_MISSING_TOKEN",401},
  {"wrong_profile",`{"request_id":"lab001","profile":"legacy-fix01"}`,token,"PROFILE_NOT_ALLOWED",403},
  {"caller_supplied_path",`{"request_id":"lab001","profile":"lab09-external-capture-exact-scope-fix02-unittest","path":"other.py"}`,token,"INVALID_REQUEST",400},
  {"trailing_second_request",`{"request_id":"lab001","profile":"lab09-external-capture-exact-scope-fix02-unittest"} {}`,token,"INVALID_TRAILING_INPUT",400},
 }
 for _,c:=range cases {t.Run(c.name,func(t *testing.T){b:=bench{token:token,fixtureRoot:t.TempDir(),receiptRoot:t.TempDir(),used:map[string]bool{},jobs:map[string]receipt{}};r:=httptest.NewRequest(http.MethodPost,"/v1/jobs",bytes.NewBufferString(c.body));if c.auth!=""{r.Header.Set("Authorization","Bearer "+c.auth)};w:=httptest.NewRecorder();b.ServeHTTP(w,r);if w.Code!=c.code||!strings.Contains(w.Body.String(),c.reason)||len(b.used)!=0||b.running{t.Fatalf("code=%d body=%s",w.Code,w.Body.String())}})}
}

func TestReceivingFailedStageLifecycle(t *testing.T){
 const token="disposable-local-test-token-32-characters"
 root:=fixture(t); if err:=os.Remove(filepath.Join(root,adapterRel));err!=nil{t.Fatal(err)}
 receipts:=t.TempDir()
 makeBench:=func()*bench{return &bench{token:token,fixtureRoot:root,receiptRoot:receipts,used:map[string]bool{},jobs:map[string]receipt{}}}
 request:=func(b *bench,method,path,body string)*httptest.ResponseRecorder{r:=httptest.NewRequest(method,path,strings.NewReader(body));r.Header.Set("Authorization","Bearer "+token);w:=httptest.NewRecorder();b.ServeHTTP(w,r);return w}
 b:=makeBench(); body:=`{"request_id":"lab008","profile":"lab09-external-capture-exact-scope-fix02-unittest"}`
 w:=request(b,http.MethodPost,"/v1/jobs",body);var got receipt
 if err:=json.Unmarshal(w.Body.Bytes(),&got);err!=nil||w.Code!=200||got.State!="HOLD"||got.ExitCode!=-1||!strings.Contains(got.Detail,"MISSING_PINNED_SOURCE"){t.Fatalf("stage did not hold: %d %s %v",w.Code,w.Body.String(),err)}
 t.Logf("stage refusal: %s; child exit=%d; HTTP=%d",got.Detail,got.ExitCode,w.Code)
 t.Run("in_memory_receipt_retrievable",func(t *testing.T){w:=request(b,http.MethodGet,"/v1/jobs/"+got.JobID,"");var r receipt;if err:=json.Unmarshal(w.Body.Bytes(),&r);err!=nil||w.Code!=200||r.JobID!=got.JobID||r.State!="HOLD"{t.Fatalf("bad receipt: %s",w.Body.String())}})
 t.Run("failed_stage_receipt_not_durable_negative_control",func(t *testing.T){es,err:=os.ReadDir(receipts);if err!=nil||len(es)!=0||got.ReceiptFile!=""||got.LogFile!=""{t.Fatalf("unexpected persistent receipt: %v %v",es,err)}})
 t.Run("same_process_duplicate_refused",func(t *testing.T){w:=request(b,http.MethodPost,"/v1/jobs",body);if w.Code!=409||!strings.Contains(w.Body.String(),"DUPLICATE_REQUEST_ID"){t.Fatalf("duplicate: %s",w.Body.String())}})
 t.Run("new_instance_loses_receipt_and_request_fence_negative_control",func(t *testing.T){next:=makeBench();w:=request(next,http.MethodGet,"/v1/jobs/"+got.JobID,"");if w.Code!=404||!strings.Contains(w.Body.String(),"JOB_NOT_FOUND"){t.Fatalf("unexpected restart restoration: %s",w.Body.String())};w=request(next,http.MethodPost,"/v1/jobs",body);var r receipt;if err:=json.Unmarshal(w.Body.Bytes(),&r);err!=nil||w.Code!=200||r.JobID==got.JobID||r.State!="HOLD"||r.ExitCode!=-1{t.Fatalf("restart duplicate: %s",w.Body.String())};t.Log("new instance accepted same request id for new HOLD; no child execution")})
}
```

### Candidate patch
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
```

### Candidate tests
```go
package main
import (
 "encoding/json"
 "os"
 "path/filepath"
 "strings"
 "testing"
)
func TestCandidateEarlyHold(t *testing.T){
 root:=fixture(t);if err:=os.Remove(filepath.Join(root,adapterRel));err!=nil{t.Fatal(err)}
 t.Run("durable_stage_hold",func(t *testing.T){
 b:=bench{fixtureRoot:root,receiptRoot:t.TempDir()};r:=b.run(jobRequest{RequestID:"stage001",Profile:memoryProfile});
 if r.State!="HOLD"||r.ExitCode!=-1||!strings.Contains(r.Detail,"MISSING_PINNED_SOURCE")||r.TestsObserved!=0{t.Fatalf("wrong result: %+v",r)}
 blob,e:=os.ReadFile(r.ReceiptFile);if e!=nil{t.Fatal(e)};var stored receipt;if e=json.Unmarshal(blob,&stored);e!=nil||stored.JobID!=r.JobID||stored.Detail!=r.Detail||stored.State!=r.State||stored.LogSHA256!=digest(nil){t.Fatalf("stored mismatch: %v %+v",e,stored)}
 log,e:=os.ReadFile(r.LogFile);if e!=nil||len(log)!=0||digest(log)!=stored.LogSHA256{t.Fatalf("log %q %v",log,e)}
 t.Log("HOLD persisted with empty child log, exit -1 and zero tests")
 })
 t.Run("receipt_directory_failure_visible",func(t *testing.T){
 p:=filepath.Join(t.TempDir(),"not-directory");if e:=os.WriteFile(p,[]byte("fixture"),0600);e!=nil{t.Fatal(e)}
 b:=bench{fixtureRoot:root,receiptRoot:p};r:=b.run(jobRequest{RequestID:"stage002",Profile:memoryProfile});if r.State!="HOLD"||r.ExitCode!=-1||!strings.Contains(r.Detail,"RECEIPT_DIR_FAILURE"){t.Fatalf("failure hidden: %+v",r)}
 })
 t.Run("existing_receipt_not_overwritten",func(t *testing.T){
 d:=t.TempDir();p:=filepath.Join(d,"existing.log");if e:=writeNew(p,[]byte("first"));e!=nil{t.Fatal(e)}
 b:=bench{receiptRoot:d};r:=b.persistReceipt(receipt{JobID:"existing",State:"HOLD",Detail:"synthetic conflict"},"new");old,e:=os.ReadFile(p);if e!=nil||string(old)!="first"||!strings.Contains(r.Detail,"LOG_WRITE_FAILURE"){t.Fatalf("overwritten or failure hidden: %s %v %+v",old,e,r)}
 })
}
```

### stage_test.log
```text
=== RUN   TestReceivingStage
=== RUN   TestReceivingStage/exact_closure_and_modes
=== RUN   TestReceivingStage/source_change_after_stage_cannot_change_staged_bytes
=== RUN   TestReceivingStage/missing_dependency
=== RUN   TestReceivingStage/extra_module_not_staged
=== RUN   TestReceivingStage/symlink_leaf_refused_even_if_bytes_match
=== RUN   TestReceivingStage/same_uid_can_change_staged_source_negative_control
--- PASS: TestReceivingStage (0.03s)
    --- PASS: TestReceivingStage/exact_closure_and_modes (0.01s)
    --- PASS: TestReceivingStage/source_change_after_stage_cannot_change_staged_bytes (0.01s)
    --- PASS: TestReceivingStage/missing_dependency (0.00s)
    --- PASS: TestReceivingStage/extra_module_not_staged (0.00s)
    --- PASS: TestReceivingStage/symlink_leaf_refused_even_if_bytes_match (0.00s)
    --- PASS: TestReceivingStage/same_uid_can_change_staged_source_negative_control (0.00s)
=== RUN   TestReceivingRequestRefusals
=== RUN   TestReceivingRequestRefusals/missing_auth
=== RUN   TestReceivingRequestRefusals/wrong_profile
=== RUN   TestReceivingRequestRefusals/caller_supplied_path
=== RUN   TestReceivingRequestRefusals/trailing_second_request
--- PASS: TestReceivingRequestRefusals (0.00s)
    --- PASS: TestReceivingRequestRefusals/missing_auth (0.00s)
    --- PASS: TestReceivingRequestRefusals/wrong_profile (0.00s)
    --- PASS: TestReceivingRequestRefusals/caller_supplied_path (0.00s)
    --- PASS: TestReceivingRequestRefusals/trailing_second_request (0.00s)
PASS
ok  	gpos.local/disposable-teen-candidate	0.041s
```

### lifecycle_test.log
```text
=== RUN   TestReceivingFailedStageLifecycle
    stage_receiving_test.go:65: stage refusal: MISSING_PINNED_SOURCE: GPOS_Teen_LAB09_FIX02/gpos_learning/adapter.py; child exit=-1; HTTP=200
=== RUN   TestReceivingFailedStageLifecycle/in_memory_receipt_retrievable
=== RUN   TestReceivingFailedStageLifecycle/failed_stage_receipt_not_durable_negative_control
=== RUN   TestReceivingFailedStageLifecycle/same_process_duplicate_refused
=== RUN   TestReceivingFailedStageLifecycle/new_instance_loses_receipt_and_request_fence_negative_control
    stage_receiving_test.go:69: new instance accepted same request id for new HOLD; no child execution
--- PASS: TestReceivingFailedStageLifecycle (0.00s)
    --- PASS: TestReceivingFailedStageLifecycle/in_memory_receipt_retrievable (0.00s)
    --- PASS: TestReceivingFailedStageLifecycle/failed_stage_receipt_not_durable_negative_control (0.00s)
    --- PASS: TestReceivingFailedStageLifecycle/same_process_duplicate_refused (0.00s)
    --- PASS: TestReceivingFailedStageLifecycle/new_instance_loses_receipt_and_request_fence_negative_control (0.00s)
PASS
ok  	gpos.local/disposable-teen-candidate	0.011s
```

### repair_first_failure.log
```text
# gpos.local/disposable-teen-candidate [gpos.local/disposable-teen-candidate.test]
./hold_persistence_test.go:24:31: b.persistReceipt undefined (type bench has no field or method persistReceipt)
FAIL	gpos.local/disposable-teen-candidate [build failed]
```

### repair_test.log
```text
=== RUN   TestCandidateEarlyHold
=== RUN   TestCandidateEarlyHold/durable_stage_hold
    hold_persistence_test.go:16: HOLD persisted with empty child log, exit -1 and zero tests
=== RUN   TestCandidateEarlyHold/receipt_directory_failure_visible
=== RUN   TestCandidateEarlyHold/existing_receipt_not_overwritten
--- PASS: TestCandidateEarlyHold (0.01s)
    --- PASS: TestCandidateEarlyHold/durable_stage_hold (0.00s)
    --- PASS: TestCandidateEarlyHold/receipt_directory_failure_visible (0.00s)
    --- PASS: TestCandidateEarlyHold/existing_receipt_not_overwritten (0.00s)
PASS
ok  	gpos.local/disposable-teen-candidate	0.014s
```
