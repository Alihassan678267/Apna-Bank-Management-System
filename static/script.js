
// ==========================================
// APNA BANK - COMPLETE DATABASE JAVASCRIPT
// ==========================================

let accounts = [];
let transactions = [];
const API = '';


// LOAD DATA FROM DATABASE
async function loadData() {
  try {
    const r1 = await fetch(API + '/accounts');
    if (!r1.ok) throw new Error("Accounts load nahi huay");

    const accountRows = await r1.json();

    accounts = accountRows.map(a => ({
      ...a,
      accNo: Number(a.acc_no),
      name: a.name,
      balance: Number(a.balance),
      status: a.status || 'Active'
    }));

    const r2 = await fetch(API + '/transactions');
    if (!r2.ok) throw new Error("Transactions load nahi huay");

    const rows = await r2.json();

    // Transaction IDs aur tamam fields preserve karein
    transactions = rows.filter(t =>
      t.is_hidden !== true
    ).map(t => ({
      ...t,
      txn_id: Number(t.txn_id),
      acc_no: Number(t.acc_no),
      to_acc_no: t.to_acc_no ? Number(t.to_acc_no) : null,
      amount: Number(t.amount)
    }));

  } catch (error) {
    console.error("Database error:", error);
    showToast("Database se data load nahi hua");
  }

  renderAll();
}


// TOAST MESSAGE
function showToast(message) {
  const toast = document.getElementById('toast');
  toast.innerText = message;
  toast.style.display = 'block';

  setTimeout(() => {
    toast.style.display = 'none';
  }, 3000);
}


// PAGE NAVIGATION
function showPage(id, btn) {
  document.querySelectorAll('.page').forEach(page =>
    page.classList.remove('show')
  );

  document.getElementById(id).classList.add('show');

  document.querySelectorAll('nav button').forEach(button =>
    button.classList.remove('active')
  );

  if (btn) btn.classList.add('active');

  renderAll();
}


function go(id) {
  showPage(id, null);
  window.scrollTo(0, 0);
}


function setAmount(inputId, value) {
  document.getElementById(inputId).value = value;
}


// CREATE ACCOUNT
async function createAccount() {
  const name = document.getElementById('cName').value.trim();
  const cnic = document.getElementById('cCnic').value.trim();
  const phone = document.getElementById('cPhone').value.trim();
  const amount = Number(document.getElementById('cAmount').value);
  const type = document.getElementById('cType').value;

  if (!name || !cnic || !phone || !Number.isFinite(amount) || amount <= 0) {
    showToast("Name, CNIC, Phone aur valid Amount enter karein");
    return;
  }

  try {
    const response = await fetch(API + '/create', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({name, cnic, phone, type, amount})
    });

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + (data.error || "Account create nahi hua"));
      return;
    }

    showToast("Account created successfully!");

    document.getElementById('cName').value = '';
    document.getElementById('cCnic').value = '';
    document.getElementById('cPhone').value = '';
    document.getElementById('cAmount').value = '';

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server connection error!");
  }
}


// DEPOSIT
async function doDeposit() {
  const accNo = Number(document.getElementById('dAcc').value);
  const amount = Number(document.getElementById('dAmount').value);

  if (!accNo || !Number.isFinite(amount) || amount <= 0) {
    showToast("Valid Account aur Amount select karein");
    return;
  }

  try {
    const response = await fetch(API + '/deposit', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({acc_no: accNo, amount})
    });

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + (data.error || "Deposit failed"));
      return;
    }

    showToast("Deposit successful!");
    document.getElementById('dAmount').value = '';

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// WITHDRAW
async function doWithdraw() {
  const accNo = Number(document.getElementById('wAcc').value);
  const amount = Number(document.getElementById('wAmount').value);

  if (!accNo || !Number.isFinite(amount) || amount <= 0) {
    showToast("Valid Account aur Amount select karein");
    return;
  }

  try {
    const response = await fetch(API + '/withdraw', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({acc_no: accNo, amount})
    });

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + (data.error || "Withdrawal failed"));
      return;
    }

    showToast("Withdrawal successful!");
    document.getElementById('wAmount').value = '';

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// TRANSFER
async function doTransfer() {
  const from = Number(document.getElementById('tFrom').value);
  const to = Number(document.getElementById('tTo').value);
  const amount = Number(document.getElementById('tAmount').value);

  if (!from || !to || !Number.isFinite(amount) || amount <= 0) {
    showToast("Valid accounts aur amount select karein");
    return;
  }

  if (from === to) {
    showToast("Same account mein transfer nahi ho sakta");
    return;
  }

  try {
    const response = await fetch(API + '/transfer', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({from, to, amount})
    });

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + (data.error || "Transfer failed"));
      return;
    }

    showToast("Transfer successful!");
    document.getElementById('tAmount').value = '';

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// UPDATE ALL DASHBOARD DATA
function renderAll() {
  const customerCount = new Set(
    accounts.map(a => a.customer_id ?? a.name)
  ).size;

  document.getElementById('statCustomer').innerText = customerCount;
  document.getElementById('statAccount').innerText = accounts.length;
  document.getElementById('statTrans').innerText = transactions.length;

  const total = accounts.reduce((sum, account) =>
    sum + account.balance, 0
  );

  document.getElementById('totalBalance').innerText =
    "Rs " + total.toLocaleString();

  // ACTIVE ACCOUNTS DROPDOWNS
  const activeAccounts = accounts.filter(a => a.status === 'Active');

  const options = activeAccounts.map(a =>
    `<option value="${a.accNo}">
      ${a.accNo} - ${escapeHTML(a.name)} (Rs ${a.balance})
    </option>`
  ).join('');

  document.getElementById('dAcc').innerHTML =
    '<option value="">Select Account</option>' + options;

  document.getElementById('wAcc').innerHTML =
    '<option value="">Select Account</option>' + options;

  document.getElementById('tFrom').innerHTML =
    '<option value="">Select Sender</option>' + options;

  document.getElementById('tTo').innerHTML =
    '<option value="">Select Receiver</option>' + options;

  // HISTORY ACCOUNT FILTER
const historyAccount = document.getElementById('historyAccount');

if (historyAccount) {
  const previousValue = historyAccount.value;

  historyAccount.innerHTML =
    '<option value="">All Accounts</option>' +
    accounts.map(a =>
      `<option value="${a.accNo}">
        ${a.accNo} - ${escapeHTML(a.name)}
      </option>`
    ).join('');

  if ([...historyAccount.options].some(o => o.value === previousValue)) {
    historyAccount.value = previousValue;
  }
}
  renderAccounts();
  renderHistory();
  renderHomeHistory();
}


// SAFE HTML TEXT
function escapeHTML(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;'
  })[char]);
}


// RENDER TRANSACTION HISTORY
function renderHistory() {
  const list = document.getElementById('historyList');
  if (!list) return;

  const search = (
    document.getElementById('historySearch')?.value || ''
  ).toLowerCase();

  const selectedType = (
    document.getElementById('historyType')?.value || ''
  ).toLowerCase();

  const selectedAccount =
    document.getElementById('historyAccount')?.value || '';

  const filtered = transactions.filter(t => {
    const text = [
      t.txn_id,
      t.acc_no,
      t.to_acc_no,
      t.txn_type,
      t.amount,
      t.created_at
    ].join(' ').toLowerCase();

    const typeMatches = !selectedType ||
      String(t.txn_type).toLowerCase().includes(selectedType);

    const accountMatches = !selectedAccount ||
      Number(t.acc_no) === Number(selectedAccount) ||
      Number(t.to_acc_no) === Number(selectedAccount);

    return text.includes(search) && typeMatches && accountMatches;
  });

  document.getElementById('historySummary').innerText =
    `Showing ${filtered.length} of ${transactions.length} transactions`;

  if (!filtered.length) {
    list.innerHTML = '<p>No transactions found.</p>';
    return;
  }

  list.innerHTML = filtered.map(t => `
    <div class="hist-item" style="
      display:flex;
      justify-content:space-between;
      align-items:center;
      flex-wrap:wrap;
      gap:12px;
      padding:14px;
      margin:10px 0;
      background:#f1f5f9;
      border-radius:10px;
    ">
      <div style="min-width:180px;">
        <b>Transaction #${t.txn_id}</b><br>
        <span>${escapeHTML(t.txn_type)}</span><br>
        <small>Account: ${t.acc_no}</small><br>
        <small>To Account: ${t.to_acc_no ?? '-'}</small><br>
        <small>${escapeHTML(t.created_at)}</small><br>
        <b>Rs ${Number(t.amount).toLocaleString()}</b>
      </div>

      <div style="display:flex;gap:7px;flex-wrap:wrap;">
        <button class="copy-btn"
          onclick="saveTransaction(${t.txn_id})">
          Save
        </button>

        <button
          onclick="archiveTransaction(${t.txn_id})"
          style="background:#dc2626;color:white;border:0;padding:8px 14px;border-radius:6px;cursor:pointer;">
          Delete
        </button>
      </div>
    </div>
  `).join('');
}


// HOME RECENT TRANSACTIONS
function renderHomeHistory() {
  const home = document.getElementById('homeHistory');

  home.innerHTML = transactions.slice(0, 3).map(t => `
    <div class="hist-item">
      <span>
        ${escapeHTML(t.txn_type)} - Account ${t.acc_no}
        ${t.to_acc_no ? ' → ' + t.to_acc_no : ''}
      </span>
      <b>Rs ${Number(t.amount).toLocaleString()}</b>
    </div>
  `).join('') || '<p>No transactions yet.</p>';
}


// SAVE / DOWNLOAD TRANSACTION RECEIPT
function saveTransaction(txnId) {
  const t = transactions.find(item =>
    Number(item.txn_id) === Number(txnId)
  );

  if (!t) {
    showToast("Transaction not found!");
    return;
  }

  const receipt = `
             APNA BANK
          TRANSACTION RECEIPT

Transaction ID: ${t.txn_id}
Account Number: ${t.acc_no}
Transaction Type: ${t.txn_type}
Amount: Rs ${t.amount}
To Account: ${t.to_acc_no ?? '-'}
Date: ${t.created_at}

Thank you for using Apna Bank.
`;

  const blob = new Blob([receipt], {
    type: 'text/plain;charset=utf-8'
  });

  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');

  link.href = url;
  link.download = `ApnaBank_Transaction_${t.txn_id}.txt`;

  document.body.appendChild(link);
  link.click();
  link.remove();

  URL.revokeObjectURL(url);

  showToast("Transaction receipt downloaded!");
}


// ARCHIVE / HIDE TRANSACTION
async function archiveTransaction(txnId) {
  const confirmed = confirm(
    "Is transaction ko History se hide karna hai? Database mein record archive rahega."
  );

  if (!confirmed) return;

  try {
    const response = await fetch(
      API + `/archive-transaction/${txnId}`,
      {method: 'POST'}
    );

    const data = await response.json();

    if (!response.ok) {
      showToast(data.error || "Transaction archive nahi hui");
      return;
    }

    showToast("Transaction History se remove ho gayi!");

    await loadData();

  } catch (error) {
    console.error(error);
    showToast("Server connection error!");
  }
}


// ACCOUNT-WISE HISTORY
function viewAccountHistory(accNo) {
  document.getElementById('historyAccount').value = String(accNo);
  document.getElementById('historySearch').value = '';
  document.getElementById('historyType').value = '';

  go('history');
  renderHistory();
}


// ACCOUNTS DISPLAY
function renderAccounts() {
  const q = (
    document.getElementById('search')?.value || ''
  ).toLowerCase();

  const list = accounts.filter(a =>
    (String(a.name).toLowerCase() + String(a.accNo)).includes(q)
  );

  document.getElementById('accountList').innerHTML =
    list.map(a => `
      <div class="acc-item">
        <div>
          <b>${escapeHTML(a.name)}</b><br>
          <small>Acc: ${a.accNo} | ${escapeHTML(a.type)}</small><br>

          <span style="
            color:${a.status === 'Active' ? '#16a34a' : '#dc2626'};
            font-weight:bold;
            font-size:13px;">
            ${escapeHTML(a.status)}
          </span>
        </div>

        <div style="text-align:right">
          <div class="bal">
            Rs ${a.balance.toLocaleString()}
          </div>

          <button onclick="viewAccountHistory(${a.accNo})"
            style="background:#0f766e;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
            Account History
          </button>

          <button onclick="window.location.href='/account-details/${a.accNo}'"
            style="background:#2563eb;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
            Account Details
          </button>

          <button onclick="editCustomer(${a.accNo})"
            style="background:#64748b;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
            Edit Customer
          </button>

          ${a.status === 'Active' ? `
            <button onclick="closeAccount(${a.accNo})"
              style="background:#d97706;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
              Close Account
            </button>
          ` : `
            <button onclick="reactivateAccount(${a.accNo})"
              style="background:#16a34a;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
              Reactivate
            </button>
          `}

          <button onclick="deleteAccount(${a.accNo})"
            style="background:#dc2626;color:white;padding:6px 10px;border:0;border-radius:5px;cursor:pointer;margin-top:6px;">
            Delete Account
          </button>
        </div>
      </div>
    `).join('') || '<p>No accounts found.</p>';
}


// PERMANENT DELETE ACCOUNT
async function deleteAccount(accNo) {
  const confirmed = confirm(
    "WARNING! This account and its transaction history will be permanently deleted. Continue?"
  );

  if (!confirmed) return;

  try {
    const response = await fetch(
      API + `/delete-account/${accNo}`,
      {method: 'DELETE'}
    );

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + data.error);
      return;
    }

    showToast("Account permanently deleted!");

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// CLOSE ACCOUNT
async function closeAccount(accNo) {
  if (!confirm("Are you sure you want to close this account?")) return;

  try {
    const response = await fetch(
      API + `/close-account/${accNo}`,
      {method: 'PUT'}
    );

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + data.error);
      return;
    }

    showToast("Account successfully closed!");

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// REACTIVATE ACCOUNT
async function reactivateAccount(accNo) {
  if (!confirm("Are you sure you want to reactivate this account?")) return;

  try {
    const response = await fetch(
      API + `/reactivate-account/${accNo}`,
      {method: 'PUT'}
    );

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + data.error);
      return;
    }

    showToast("Account successfully reactivated!");

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// EDIT CUSTOMER
async function editCustomer(accNo) {
  const account = accounts.find(a => a.accNo === accNo);

  if (!account) {
    showToast("Account not found!");
    return;
  }

  const name = prompt("Enter Customer Name:", account.name);
  if (name === null) return;

  const cnic = prompt("Enter CNIC:", account.cnic || '');
  if (cnic === null) return;

  const phone = prompt("Enter Phone Number:", account.phone || '');
  if (phone === null) return;

  if (!name.trim() || !cnic.trim() || !phone.trim()) {
    showToast("All fields are required!");
    return;
  }

  try {
    const response = await fetch(
      API + `/update-customer/${accNo}`,
      {
        method: 'PUT',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          name: name.trim(),
          cnic: cnic.trim(),
          phone: phone.trim()
        })
      }
    );

    const data = await response.json();

    if (!response.ok) {
      showToast("Error: " + data.error);
      return;
    }

    showToast(data.message || "Customer information updated!");

    await loadData();
    go('accounts');

  } catch (error) {
    console.error(error);
    showToast("Server error!");
  }
}


// START APPLICATION
loadData();
