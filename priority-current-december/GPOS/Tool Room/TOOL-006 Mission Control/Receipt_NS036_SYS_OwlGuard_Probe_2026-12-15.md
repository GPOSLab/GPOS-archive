# NS036-SYS / OwlGuard focused exception probe / 2026-12-15
Scope: independent Worker B host-only disposable source probe; original status PENDING_RETURN_READBACK. Morning admission file_00000000ab2081f5ab266a011cb88eac recovered; prior closeout file_00000000251881f58987c3bc206efaae (6847 B), TOOL007 file_000000004b8481f58c9cdb461b481f39 and LAB01 CURRENT file_000000008bfc81f5a513dc1874551ddb read. No dependency on NS035. Later CURRENT search returned no newer applicable product checkpoint; not exhaustive. Archive file_000000008db481f58db54f2a169c7aaf raw 1144033 B, measured SHA256 63249e25cb8fd8fb7da5e6b7bb05f7dc963150f5255be8392b75f3505eb926d1 matches assigned pin.

## One new focused specimen
Exact synthetic UTF-8 fixture (LF after each line):
```
||ad.example^
@@||ad.example^$script,match-case
```
Resource https://ad.example/a; page https://site.example/; main=false,on=true,bypass=false; type UNKNOWN, party UNKNOWN. No actual URLs fetched. Expected conservative safety behavior: HOLD_POSSIBLE_EXCEPTION (or explicit unsupported-exception hold), not an unqualified SHADOW_MATCH when a relevant exception cannot be resolved. This is proposed safety expectation, not mature-engine oracle or existing guaranteed contract.

Source: OwlGuard.load counts unsupported exception as held_exception but does not index it. ContextGate.relevant recognizes script, parse rejects match-case, load increments held but does not index. Drone.decide only considers indexed entries; held exception count does not affect decision. PageExceptionGate does not recognize this exception. Historical LAB08 already documented unsupported exceptions generally; combined CleanDroneParity compares same parser, StreamingStageTest checks pins/close/cleanup and four decisions, SubsystemTest covers supported exception and unknown typed block, not this explicit mixed unsupported modifier specimen. No claim globally novel.

Reproduce from exact archive extracted in disposable directory: create fixture above; write Probe.java:
```java
package com.gpos.micrathene.local;
import java.nio.file.*;
public class Probe {public static void main(String[] args)throws Exception{
 Path f=Paths.get(args[0]); OwlGuard o=new OwlGuard(null); PageExceptionGate g=new PageExceptionGate(); ContextGate c=new ContextGate(); o.load(f);g.load(f);c.load(f);
 System.out.println("counts="+o.counts+" contextHeld="+c.held);
 System.out.println("actual="+Drone.decide(o,g,c,"https://ad.example/a","https://site.example/",false,true,false,ContextGate.Type.UNKNOWN,ContextGate.Party.UNKNOWN));
}}
```
From archive root: javac --release 8 -d /tmp/ns036classes src/com/gpos/micrathene/local/*.java Probe.java (create output directory first); java -cp /tmp/ns036classes com.gpos.micrathene.local.Probe fixture.txt. Actual local compile succeeded with three Java 8 obsolescence warnings. One invocation returned:
```
counts={held_exception=1, network_candidate=1} contextHeld=1
actual=SHADOW_MATCH
```
Null baseline is unused by exact direct evaluator; no mock engine, no public subsystem/staging qualification. Actual candidate classes unchanged. No historical suite or benchmark replay. No oracle, native context or field test. This demonstrates one known-class gap concretely, not regression caused by DRONE. Next proof: independently inspect this fixture and define bounded applicable unsupported-exception hold with positive/negative controls before any candidate change; no blanket global suppression or implementation authorized here.

GPOS ORANGE exception safety seam; GREEN exact scoped host observation; DM agrees, PURPLE product/native/enforcement HOLD. Jerry distinguishes counted from decision-effective; Marusya additive receipt only; Dobby/Gertruda/Bone Smuggler capture product-only finding for appraisal, no Bone/XP or promotion. Methods APPLIED_IN_CHAT. Core v0.3+AM001 CURRENT, v0.4 HOLD, R014F OPEN, LAB19 RED, STOP-I unqualified, FREEZE-01/Shuttle live/construction HOLD, original LAB01 binary HOLD, RWOB PARKED. A03 source-only, installed LKG/signing/data protected. No external dispatch, live changes, install, spend, deployment, new authority or replay. Own run ID UNKNOWN; authenticated binding UNKNOWN. No own terminal status asserted.
