// Offline verification of the synthetic Java example. Reads stdin only.
'use strict';
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');

function audit(text) {
  const lines = text.replace(/\r?\n$/, '').split(/\r?\n/);
  const allowed = new Set(['account:FORM_ACCEPTED','account:FORM_REJECTED','account:SIGNED_OUT']);
  return {events: lines.length, rejected: lines.filter(x => !allowed.has(x)).length};
}
if (process.argv.includes('--test')) {
  assert.deepEqual(audit('account:FORM_ACCEPTED\r\n'), {events:1, rejected:0});
  assert.equal(audit('account:FORM_ACCEPTED extra').rejected, 1);
  assert.equal(audit('account:SIGNED_OUT\nprivate-marker').rejected, 1);
  assert.equal(audit('').rejected, 1);
  console.log('PASS: 4 diagnostic format checks');
} else {
  const result = audit(readFileSync(0, 'utf8'));
  console.log(JSON.stringify(result));
  if (result.rejected || result.events !== 6) process.exitCode = 1;
}
