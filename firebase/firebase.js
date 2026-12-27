// Firebase layer: anonymous sign-in and the online copy of a save. No game code in here.
// `npm run build:firebase` bundles this with the SDK into firebase.bundle.js.
import { initializeApp } from "firebase/app";
import { initializeAuth, indexedDBLocalPersistence, browserLocalPersistence, signInAnonymously, connectAuthEmulator } from "firebase/auth";
import { getFirestore, doc, getDoc, setDoc, serverTimestamp, connectFirestoreEmulator } from "firebase/firestore/lite";
import config from "./firebase-config.js";

const app = initializeApp(config), db = getFirestore(app);
const auth = initializeAuth(app, { persistence: [indexedDBLocalPersistence, browserLocalPersistence] });
if (config.emulators) {                                // local testing only
  connectAuthEmulator(auth, config.emulators.auth, { disableWarnings: true });
  connectFirestoreEmulator(db, ...config.emulators.firestore);
}
const save = uid => doc(db, "saves", uid);

/* the player this browser already has, or null */
export const currentPlayer = async () => { await auth.authStateReady(); return auth.currentUser?.uid || null; };
/* signs in without asking for anything; gives back the same player if there already is one */
export const signIn = async () => (await signInAnonymously(auth)).user.uid;

/* one document per player at /saves/{uid} */
export const saveGame = (uid, data) => setDoc(save(uid), { data, updatedAt: serverTimestamp() });
export async function loadGame(uid) { const d = await getDoc(save(uid)); return d.exists() ? d.data().data : null; }
