function TransactionList({ transactions }) {
  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="text-xl font-semibold text-slate-900">Transactions</h2>
        <span className="rounded-full bg-slate-100 px-3 py-1 text-sm text-slate-600">
          {transactions.length} records
        </span>
      </div>

      {transactions.length === 0 ? (
        <p className="text-slate-500">No transactions found.</p>
      ) : (
        <div className="space-y-3">
          {transactions.map((item) => (
            <div
              key={item.id}
              className="flex flex-col gap-3 rounded-xl border border-slate-200 p-4 md:flex-row md:items-center md:justify-between"
            >
              <div>
                <h3 className="text-lg font-semibold text-slate-900">
                  {item.title}
                </h3>
                <p className="text-sm text-slate-500">
                  {item.category} • {item.type} • {item.transaction_date}
                </p>
                {item.notes ? (
                  <p className="mt-1 text-sm text-slate-400">{item.notes}</p>
                ) : null}
              </div>

              <div
                className={`rounded-full px-4 py-2 text-sm font-semibold ${
                  item.type === "income"
                    ? "bg-green-100 text-green-700"
                    : "bg-red-100 text-red-700"
                }`}
              >
                ₹ {item.amount}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default TransactionList;