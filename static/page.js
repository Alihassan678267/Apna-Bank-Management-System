
// ======================================
// APNA BANK - NEW HTML PAGES JAVASCRIPT
// ======================================

async function submitBankForm(event, endpoint, successMessage) {
    event.preventDefault();

    const form = event.target;
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());

    // Convert amount to number
    if (data.amount !== undefined) {
        data.amount = Number(data.amount);
    }

    // Transfer API expects these exact keys
    if (endpoint === "/transfer") {
        data.from = Number(data.from);
        data.to = Number(data.to);
    }

    if (data.acc_no !== undefined) {
        data.acc_no = Number(data.acc_no);
    }

    try {
        const response = await fetch(endpoint, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Something went wrong.");
            return;
        }

        alert(successMessage);

        form.reset();

        if (endpoint === "/create") {
            window.location.href = "/accounts-page";
        } else {
            window.location.href = "/transactions-page";
        }

    } catch (error) {
        alert("Server connection failed. Please check Flask.");
        console.error(error);
    }
}


// CREATE ACCOUNT FORM
document.addEventListener("DOMContentLoaded", function () {

    const createForm = document.getElementById("createAccountForm");

    if (createForm) {
        createForm.addEventListener("submit", function (event) {
            submitBankForm(
                event,
                "/create",
                "Account created successfully!"
            );
        });
    }


    // DEPOSIT FORM
    const depositForm = document.getElementById("depositForm");

    if (depositForm) {
        depositForm.addEventListener("submit", function (event) {
            submitBankForm(
                event,
                "/deposit",
                "Deposit successful!"
            );
        });
    }


    // WITHDRAW FORM
    const withdrawForm = document.getElementById("withdrawForm");

    if (withdrawForm) {
        withdrawForm.addEventListener("submit", function (event) {
            submitBankForm(
                event,
                "/withdraw",
                "Withdrawal successful!"
            );
        });
    }


    // TRANSFER FORM
    const transferForm = document.getElementById("transferForm");

    if (transferForm) {
        transferForm.addEventListener("submit", function (event) {
            submitBankForm(
                event,
                "/transfer",
                "Transfer successful!"
            );
        });
    }

});

// SAVE TRANSACTION RECEIPT
function saveTransaction(id, acc, type, amount, toAcc, date) {

    const receipt = `
APNA BANK
Transaction Receipt

Transaction ID: ${id}
Account Number: ${acc}
Transaction Type: ${type}
Amount: Rs. ${amount}
To Account: ${toAcc}
Date: ${date}
`;

    const blob = new Blob([receipt], {
        type: "text/plain"
    });

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = `Transaction_${id}.txt`;

    link.click();

    URL.revokeObjectURL(url);
}


// ARCHIVE TRANSACTION
async function archiveTransaction(txnId) {

    const confirmDelete = confirm(
        "Are you sure you want to hide this transaction from History?"
    );

    if (!confirmDelete) return;

    try {
        const response = await fetch(
            `/archive-transaction/${txnId}`,
            {
                method: "POST"
            }
        );

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Unable to archive transaction.");
            return;
        }

        alert("Transaction removed from History successfully!");

        window.location.reload();

    } catch (error) {
        alert("Server connection failed.");
        console.error(error);
    }
}


// HISTORY SEARCH AND FILTER
document.addEventListener("DOMContentLoaded", function () {

    const search = document.getElementById("historySearch");
    const filter = document.getElementById("typeFilter");
    const table = document.getElementById("historyTable");

    if (!search || !filter || !table) return;

    function filterHistory() {

        const query = search.value.toLowerCase();
        const selectedType = filter.value.toLowerCase();

        const rows = table.querySelectorAll("tbody tr");

        rows.forEach(row => {

            const text = row.innerText.toLowerCase();
            const type = row.cells[2]?.innerText.toLowerCase() || "";

            const matchesSearch = text.includes(query);
            const matchesType =
                !selectedType || type.includes(selectedType);

            row.style.display =
                matchesSearch && matchesType ? "" : "none";
        });
    }

    search.addEventListener("input", filterHistory);
    filter.addEventListener("change", filterHistory);

});
