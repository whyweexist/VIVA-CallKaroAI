import {store} from '../src/store.js';import {seed} from '../src/fixtures.js';const s=store('data/demo-v2.sqlite');seed(s);s.db.close();console.log('Synthetic demo data seeded.');
