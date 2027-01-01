import {initialState, type DemoState} from "./demo";
const KEY="asd-careassist-demo-v1";
export function loadDemo():DemoState {
  try {
    const raw=localStorage.getItem(KEY);
    if(raw){const value=JSON.parse(raw) as DemoState; if(value.schema===1&&Array.isArray(value.audit)&&Array.isArray(value.plans)&&Array.isArray(value.evidence)&&value.consent&&value.intake) return value;}
  } catch { /* fall back to a new demo */ }
  return initialState();
}
export function saveDemo(value:DemoState): boolean { try { localStorage.setItem(KEY,JSON.stringify(value)); return true; } catch { return false; } }
