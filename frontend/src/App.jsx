import { useEffect, useRef, useState } from 'react'
import Chart from 'chart.js/auto'

const DEFS = {
  M01: {
    ten: 'Số người học theo ngành, năm học',
    cong_thuc: 'M01(ngành, năm) = Số lượng sinh viên duy nhất thuộc ngành trong năm học đó',
    nguon: 'nguoi_hoc_nam, dm_nganh',
    don_vi: 'người',
  },
  M02: {
    ten: 'Tỷ lệ nữ theo năm học',
    cong_thuc: 'M02(năm) = (Số sinh viên nữ trong năm / Tổng số sinh viên trong năm) × 100%',
    nguon: 'nguoi_hoc_nam.gioi_tinh',
    don_vi: '%',
  },
  M03: {
    ten: 'Số người học thôi học theo năm',
    cong_thuc: 'M03(năm) = Số lượng sinh viên duy nhất có trạng thái thôi học trong năm học đó',
    nguon: 'nguoi_hoc_nam.trang_thai',
    don_vi: 'người',
  },
  M04: {
    ten: 'Tỷ lệ thôi học tích lũy khóa 2022',
    cong_thuc: 'M04(K2022) = (Số sinh viên khóa 2022 đã thôi học / Tổng số sinh viên khóa 2022) × 100%',
    nguon: 'nguoi_hoc_nam (khoa_tuyen=2022)',
    don_vi: '%',
  },
  M05: {
    ten: 'Tỷ lệ tốt nghiệp đúng hạn khóa 2022',
    cong_thuc: 'M05(K2022) = (Số sinh viên khóa 2022 tốt nghiệp năm 2025-2026 / Tổng số sinh viên khóa 2022) × 100%',
    nguon: 'nguoi_hoc_nam (khoa_tuyen=2022)',
    don_vi: '%',
  },
  M06: {
    ten: 'Số giảng viên/cán bộ theo đơn vị, năm học',
    cong_thuc: 'M06(đơn vị, năm) = Số lượng cán bộ duy nhất thuộc đơn vị trong năm học đó',
    nguon: 'can_bo_nam, dm_don_vi',
    don_vi: 'người',
  },
  M07: {
    ten: 'Tỷ lệ cán bộ có học vị Tiến sĩ',
    cong_thuc: 'M07(năm) = (Số cán bộ có học vị Tiến sĩ / Tổng số cán bộ trong năm) × 100%',
    nguon: 'can_bo_nam.hoc_vi',
    don_vi: '%',
  },
  M08: {
    ten: 'Tỷ lệ người học / cán bộ theo đơn vị',
    cong_thuc: 'M08(đơn vị, năm) = Số sinh viên đang học của đơn vị / Số cán bộ của đơn vị',
    nguon: 'nguoi_hoc_nam, dm_nganh, can_bo_nam',
    don_vi: 'lần',
  },
  M09: {
    ten: 'Số chương trình đào tạo đang áp dụng',
    cong_thuc: 'M09(năm) = Số lượng chương trình đào tạo duy nhất có sinh viên đang học trong năm đó',
    nguon: 'nguoi_hoc_nam.ma_ctdt',
    don_vi: 'chương trình',
  },
}

const YEARS = ['2022-2023', '2023-2024', '2024-2025', '2025-2026']

function DonutMini({ pct, color }) {
  const ref = useRef(null)
  useEffect(() => {
    const chart = new Chart(ref.current, {
      type: 'doughnut',
      data: {
        datasets: [{ data: [pct, Math.max(0, 100 - pct)], backgroundColor: [color, '#e2e8f0'], borderWidth: 0, borderRadius: 6 }],
      },
      options: { cutout: '74%', plugins: { legend: { display: false }, tooltip: { enabled: false } }, responsive: true, maintainAspectRatio: true },
    })
    return () => chart.destroy()
  }, [pct, color])
  return <canvas ref={ref} />
}

export default function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(() => sessionStorage.getItem('admin_auth') === '1')
  const [currentUser, setCurrentUser] = useState(() => sessionStorage.getItem('admin_user') || 'admin')
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [loginError, setLoginError] = useState('')
  const [tab, setTab] = useState('overview')
  const [rows, setRows] = useState([])
  const [source, setSource] = useState('Đang tải...')
  const [currentYear, setCurrentYear] = useState('2025-2026')
  const [filterYear, setFilterYear] = useState('ALL')
  const [filterDim, setFilterDim] = useState('ALL')
  const [modalId, setModalId] = useState(null)

  const trendRef = useRef(null)
  const barM06Ref = useRef(null)
  const radarRef = useRef(null)
  const gaugeRef = useRef(null)

  useEffect(() => {
    fetch('/api/chi_so')
      .then((r) => r.json())
      .then((res) => {
        setRows(res.data || [])
        setSource(res.source || 'API')
      })
      .catch(() => setSource('Lỗi kết nối backend (port 8000)'))
  }, [])

  const getVal = (ma, ky, chieu = 'toàn trường') => {
    const found = rows.find((r) => r.ma_chi_so === ma && (r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky) === ky && r.chieu === chieu)
    return found ? Number(found.gia_tri) : null
  }

  useEffect(() => {
    if (!isLoggedIn || tab !== 'overview' || rows.length === 0 || !trendRef.current) return

    const tCtx = trendRef.current.getContext('2d')
    const grad = tCtx.createLinearGradient(0, 0, 0, 220)
    grad.addColorStop(0, 'rgba(37, 99, 235, 0.28)')
    grad.addColorStop(1, 'rgba(37, 99, 235, 0.01)')

    const c1 = new Chart(tCtx, {
      type: 'line',
      data: {
        labels: YEARS,
        datasets: [{
          label: 'Tổng sinh viên (M01-tong)',
          data: YEARS.map((y) => getVal('M01-tong', y)),
          borderColor: '#2563eb', backgroundColor: grad, borderWidth: 3, fill: true, tension: 0.35,
          pointBackgroundColor: '#ffffff', pointBorderColor: '#2563eb', pointBorderWidth: 3, pointRadius: 5,
        }],
      },
      options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, max: 280 }, x: { grid: { display: false } } } },
    })

    const m06Rows = rows.filter((r) => r.ma_chi_so === 'M06' && (r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky) === currentYear)
    const c2 = new Chart(barM06Ref.current, {
      type: 'bar',
      data: {
        labels: m06Rows.length ? m06Rows.map((r) => r.chieu.replace('Khoa ', '').replace(' (lab)', '')) : ['CNTT', 'Ngoại ngữ', 'Toán'],
        datasets: [{ label: 'Số cán bộ', data: m06Rows.length ? m06Rows.map((r) => r.gia_tri) : [0, 0, 0], backgroundColor: ['#2563eb', '#22c55e', '#4f46e5'], borderRadius: 10, barThickness: 22 }],
      },
      options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, max: 25 }, x: { grid: { display: false } } } },
    })

    const nuVal = getVal('M02', currentYear) ?? 0
    const tnVal = currentYear === '2022-2023' ? (getVal('M05', 'khóa 2022') ?? 0) : 0
    const tsVal = getVal('M07', currentYear) ?? 0
    const thVal = currentYear === '2022-2023' ? (getVal('M04', 'khóa 2022') ?? 0) : 0

    const c3 = new Chart(radarRef.current, {
      type: 'radar',
      data: {
        labels: ['M02 Nữ', 'M05 Tốt nghiệp', 'M07 Tiến sĩ', 'M04 Thôi học'],
        datasets: [{ label: 'Tỷ lệ (%)', data: [nuVal, tnVal, tsVal, thVal], backgroundColor: 'rgba(34, 197, 94, 0.2)', borderColor: '#16a34a', borderWidth: 2 }],
      },
      options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { r: { beginAtZero: true, max: 100, ticks: { display: false } } } },
    })

    const c4 = new Chart(gaugeRef.current, {
      type: 'doughnut',
      data: { datasets: [{ data: [tsVal, Math.max(0, 100 - tsVal)], backgroundColor: ['#22c55e', '#e2e8f0'], borderWidth: 0, borderRadius: 8 }] },
      options: { rotation: -90, circumference: 180, cutout: '75%', responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { enabled: false } } },
    })

    return () => { c1.destroy(); c2.destroy(); c3.destroy(); c4.destroy() }
  }, [isLoggedIn, tab, rows, currentYear])

  const sv = getVal('M01-tong', currentYear)
  const gv = getVal('M06-tong', currentYear)
  const tn = currentYear === '2022-2023' ? getVal('M05', 'khóa 2022') : null
  const nu = getVal('M02', currentYear)

  const kpiCards = [
    { id: 'M01', title: 'Tổng sinh viên', pct: sv !== null ? Math.round((sv / 260) * 100) : 0, val: sv !== null ? sv : 'Không có dữ liệu', sub: `Năm ${currentYear}`, chip: sv !== null ? `${sv} SV` : 'N/A', color: '#2563eb' },
    { id: 'M06', title: 'Tổng giảng viên', pct: gv !== null ? 100 : 0, val: gv !== null ? gv : 'Không có dữ liệu', sub: gv !== null ? `Năm ${currentYear}` : `Không có dữ liệu ${currentYear}`, chip: gv !== null ? `${gv} CB` : 'N/A', color: '#4f46e5' },
    { id: 'M05', title: 'Tốt nghiệp ĐH', pct: tn !== null ? tn : 0, val: tn !== null ? `${tn}%` : 'Không có dữ liệu', sub: tn !== null ? 'Khóa 2022 (94/123)' : 'Chỉ tính khóa 2022', chip: tn !== null ? `${tn}%` : 'N/A', color: '#16a34a' },
    { id: 'M02', title: 'Tỷ lệ nữ', pct: nu !== null ? nu : 0, val: nu !== null ? `${nu}%` : 'Không có dữ liệu', sub: `Năm ${currentYear}`, chip: nu !== null ? `${nu}%` : 'N/A', color: '#0ea5e9' },
  ]

  const nganhRows = rows.filter((r) => r.ma_chi_so === 'M01' && (r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky) === currentYear).sort((a, b) => b.gia_tri - a.gia_tri)
  const maxNganh = Math.max(...nganhRows.map((r) => r.gia_tri), 1)
  const m08Rows = rows.filter((r) => r.ma_chi_so === 'M08' && (r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky) === currentYear)
  const m03Rows = rows.filter((r) => r.ma_chi_so === 'M03' && (r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky) === currentYear)

  const uniqueYears = [...new Set(rows.map((r) => r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky))]
  const uniqueDims = [...new Set(rows.map((r) => r.chieu))]
  const filteredTable = rows.filter((r) => {
    const yr = r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky
    return (filterYear === 'ALL' || yr === filterYear) && (filterDim === 'ALL' || r.chieu === filterDim)
  })

  const modalDef = modalId ? DEFS[modalId] || DEFS.M01 : null

  const handleLogin = (e) => {
    e.preventDefault()
    if ((username === 'admin' || username === 'nhom20') && password === '123456') {
      sessionStorage.setItem('admin_auth', '1')
      sessionStorage.setItem('admin_user', username)
      setCurrentUser(username)
      setIsLoggedIn(true)
      setLoginError('')
    } else {
      setLoginError('Sai tài khoản hoặc mật khẩu!')
    }
  }

  const handleLogout = () => {
    sessionStorage.removeItem('admin_auth')
    sessionStorage.removeItem('admin_user')
    setIsLoggedIn(false)
    setUsername('')
    setPassword('')
  }

  if (!isLoggedIn) {
    return (
      <div className="min-h-screen flex items-center justify-center p-4">
        <div className="glass-card rounded-[28px] max-w-md w-full p-8 shadow-2xl border border-white/80">
          <div className="text-center mb-6">
            <div className="w-16 h-16 mx-auto mb-3 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-500 text-white flex items-center justify-center text-2xl font-bold shadow-lg shadow-blue-500/25">
              LH
            </div>
            <h1 className="text-xl font-extrabold text-slate-800">Đăng nhập Quản trị viên</h1>
            <p className="text-xs text-slate-500 mt-1">Dashboard Kiểm Định Chất Lượng — Nhóm 20 (SRS-TTTN-E3)</p>
          </div>
          <form onSubmit={handleLogin} className="space-y-4">
            <div>
              <label className="block text-xs font-bold text-slate-600 mb-1">Tài khoản</label>
              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="admin"
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
                required
              />
            </div>
            <div>
              <label className="block text-xs font-bold text-slate-600 mb-1">Mật khẩu</label>
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••"
                className="w-full px-3.5 py-2.5 rounded-xl border border-slate-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
                required
              />
            </div>
            {loginError && <div className="text-xs font-semibold text-rose-600 bg-rose-50 px-3 py-2 rounded-lg">{loginError}</div>}
            <button type="submit" className="w-full py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-sm shadow-md shadow-blue-500/25 transition">
              Đăng nhập
            </button>
          </form>
          <div className="mt-4 text-center text-[11px] text-slate-400">
            Tài khoản mặc định: <code className="bg-slate-100 px-1.5 py-0.5 rounded text-slate-600">admin</code> / <code className="bg-slate-100 px-1.5 py-0.5 rounded text-slate-600">123456</code>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-[1440px] mx-auto rounded-[28px] bg-[#f4f7fc] shadow-2xl border border-white/80 overflow-hidden grid grid-cols-1 lg:grid-cols-[230px_1fr]">
      <aside className="bg-white border-r border-slate-100 p-6 flex flex-col justify-between gap-6">
        <div>
          <div className="text-center mb-8">
            <div className="relative w-16 h-16 mx-auto mb-3 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-500 text-white flex items-center justify-center text-2xl font-bold shadow-lg shadow-blue-500/25">
              {currentUser === 'nhom20' ? 'LH' : currentUser.slice(0, 2).toUpperCase()}
              <span className="absolute -top-1 -right-1 w-6 h-6 rounded-full bg-emerald-500 text-white text-[11px] font-bold flex items-center justify-center border-2 border-white">9</span>
            </div>
            <div className="font-bold text-slate-800 text-sm">{currentUser === 'nhom20' ? 'Lê Thanh Hiếu' : 'Quản trị viên (Admin)'}</div>
          </div>
          <nav className="space-y-1.5 text-sm font-medium">
            <button onClick={() => setTab('overview')} className={`w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl transition ${tab === 'overview' ? 'bg-blue-50 text-blue-600 font-semibold' : 'text-slate-500 hover:bg-slate-50'}`}>
              <span>🏠</span> Tổng quan
            </button>
            <button onClick={() => setTab('table')} className={`w-full flex items-center gap-3 px-3.5 py-2.5 rounded-xl transition ${tab === 'table' ? 'bg-blue-50 text-blue-600 font-semibold' : 'text-slate-500 hover:bg-slate-50'}`}>
              <span>📋</span> Bảng Chỉ Số
            </button>
          </nav>
        </div>
        <button onClick={handleLogout} className="w-full flex items-center justify-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold text-rose-600 bg-rose-50 hover:bg-rose-100 transition">
          <span>🚪</span> Đăng xuất
        </button>
      </aside>

      <main className="p-5 md:p-7 space-y-5 min-w-0">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-xl md:text-2xl font-extrabold text-slate-800 tracking-tight">
              {tab === 'overview' ? 'Dashboard Kiểm Định Chất Lượng' : 'Bảng tổng hợp chỉ số'}
            </h1>
            <p className="text-xs text-slate-500 mt-0.5">
              Nguồn: <code className="font-mono text-blue-600 font-semibold">{source}</code> ({rows.length} dòng) • SRS-TTTN-E3 — Nhóm 20
            </p>
          </div>
          {tab === 'overview' && (
            <div className="bg-white border border-slate-200 rounded-full p-1 flex gap-1 shadow-sm">
              {YEARS.map((y) => (
                <button key={y} onClick={() => setCurrentYear(y)} className={`px-3 py-1 rounded-full text-xs font-semibold transition ${currentYear === y ? 'bg-blue-600 text-white shadow-sm' : 'text-slate-500 hover:text-blue-600'}`}>
                  {y}
                </button>
              ))}
            </div>
          )}
        </header>

        {tab === 'overview' ? (
          <div className="grid grid-cols-1 xl:grid-cols-[minmax(0,1fr)_300px] gap-5 items-start">
            <div className="space-y-5 min-w-0">
              <section className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {kpiCards.map((c) => (
                  <div key={c.id} className="glass-card kpi-card rounded-2xl p-4 flex flex-col justify-between">
                    <div className="flex items-center justify-between mb-2">
                      <span className="text-xs font-bold text-slate-700">{c.title}</span>
                      <span className="text-[10px] font-bold px-2 py-0.5 rounded-full bg-blue-50 text-blue-600">{c.id}</span>
                    </div>
                    <div className="flex items-center gap-3 my-2">
                      <div className="relative w-14 h-14 flex-shrink-0">
                        <DonutMini pct={c.pct} color={c.color} />
                        <div className="absolute inset-0 flex items-center justify-center text-[11px] font-extrabold text-slate-700">{Math.round(c.pct)}%</div>
                      </div>
                      <div>
                        <div className="text-xl font-extrabold text-slate-800 leading-tight">{c.val}</div>
                        <div className="text-[11px] text-slate-400 mt-0.5">{c.sub}</div>
                      </div>
                    </div>
                    <div className="flex items-center justify-between pt-2 border-t border-slate-100">
                      <span className="text-xs font-bold bg-slate-100 text-slate-700 px-2.5 py-1 rounded-lg">{c.chip}</span>
                      <button onClick={() => setModalId(c.id)} className="text-[11px] font-semibold bg-blue-600 hover:bg-blue-700 text-white px-2.5 py-1 rounded-lg transition shadow-sm">
                        Công thức ↗
                      </button>
                    </div>
                  </div>
                ))}
              </section>

              <section className="glass-card rounded-2xl p-5">
                <div className="flex items-center justify-between mb-3">
                  <div>
                    <h2 className="text-sm font-bold text-slate-800">Phân tích xu hướng người học toàn trường (M01-tong)</h2>
                    <p className="text-xs text-slate-400">Biến động quy mô sinh viên qua 4 năm học (2022-2023 → 2025-2026)</p>
                  </div>
                  <span className="text-[11px] font-bold px-2.5 py-1 rounded-full bg-blue-50 text-blue-600">2022 – 2026</span>
                </div>
                <div className="h-56 w-full"><canvas ref={trendRef} /></div>
              </section>

              <section className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="glass-card rounded-2xl p-5">
                  <div className="flex items-center justify-between mb-4">
                    <h2 className="text-sm font-bold text-slate-800">Người học theo ngành (M01)</h2>
                    <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-blue-50 text-blue-600">{currentYear}</span>
                  </div>
                  <div className="space-y-3.5">
                    {nganhRows.map((r) => (
                      <div key={r.chieu}>
                        <div className="flex justify-between text-xs mb-1">
                          <span className="font-medium text-slate-600">{r.chieu}</span>
                          <span className="font-bold text-slate-800">{r.gia_tri} SV</span>
                        </div>
                        <div className="h-2.5 bg-slate-100 rounded-full overflow-hidden">
                          <div className="h-full bg-gradient-to-r from-blue-500 to-indigo-600 rounded-full" style={{ width: `${(r.gia_tri / maxNganh) * 100}%` }} />
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="glass-card rounded-2xl p-5 space-y-3">
                  <div className="flex items-center justify-between">
                    <h2 className="text-sm font-bold text-slate-800">Tỷ lệ SV/GV (M08) &amp; Thôi học (M03)</h2>
                    <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-indigo-50 text-indigo-600">Đơn vị &amp; Năm</span>
                  </div>
                  <table className="w-full text-xs">
                    <thead><tr className="text-slate-400 border-b border-slate-100"><th className="py-1.5 text-left">Đơn vị (M08 {currentYear})</th><th className="py-1.5 text-right">SV/CB</th></tr></thead>
                    <tbody className="divide-y divide-slate-50">
                      {m08Rows.length ? m08Rows.map((r) => <tr key={r.chieu}><td className="py-1.5 text-slate-600">{r.chieu}</td><td className="py-1.5 text-right font-bold text-blue-600">{r.gia_tri} lần</td></tr>) : <tr><td colSpan={2} className="py-2 text-center text-slate-400">Không có dữ liệu</td></tr>}
                    </tbody>
                  </table>
                  <table className="w-full text-xs">
                    <thead><tr className="text-slate-400 border-b border-slate-100"><th className="py-1.5 text-left">Năm học (M03)</th><th className="py-1.5 text-right">Thôi học</th></tr></thead>
                    <tbody className="divide-y divide-slate-50">
                      {m03Rows.map((r) => <tr key={r.nam_hoc_hoac_khoa || r.nam_hoc}><td className="py-1.5 text-slate-600">{r.nam_hoc_hoac_khoa || r.nam_hoc}</td><td className="py-1.5 text-right font-bold text-rose-600">{r.gia_tri} người</td></tr>)}
                    </tbody>
                  </table>
                </div>
              </section>
            </div>

            <div className="space-y-5 min-w-0">
              <div className="glass-card rounded-2xl p-5">
                <div className="flex items-center justify-between mb-3">
                  <h2 className="text-sm font-bold text-slate-800">Cán bộ theo đơn vị (M06)</h2>
                  <span className="text-[11px] font-bold px-2 py-0.5 rounded-full bg-emerald-50 text-emerald-600">{currentYear}</span>
                </div>
                <div className="h-36"><canvas ref={barM06Ref} /></div>
              </div>

              <div className="glass-card rounded-2xl p-5">
                <div className="flex items-center justify-between mb-2">
                  <h2 className="text-sm font-bold text-slate-800">Tổng hợp tỷ lệ (%)</h2>
                  <span className="text-[11px] font-bold px-2 py-0.5 rounded-full bg-blue-50 text-blue-600">{currentYear}</span>
                </div>
                <div className="h-48"><canvas ref={radarRef} /></div>
              </div>

              <div className="glass-card rounded-2xl p-5 space-y-3">
                <div className="flex items-center justify-between">
                  <h2 className="text-sm font-bold text-slate-800">Chỉ số hoạt động</h2>
                  <span className="text-[11px] font-bold px-2 py-0.5 rounded-full bg-slate-100 text-slate-600">{currentYear}</span>
                </div>
                <div className="flex items-center justify-between bg-slate-50 rounded-xl p-3">
                  <div><div className="text-base font-extrabold text-slate-800">{getVal('M09', currentYear) !== null ? `${getVal('M09', currentYear)} CTĐT` : 'Không có dữ liệu'}</div><div className="text-[11px] text-slate-500">M09 — Chương trình đang áp dụng</div></div>
                  <span className="px-2.5 py-1 rounded-lg bg-blue-600 text-white text-xs font-bold">M09</span>
                </div>
                <div className="pt-2 text-center">
                  <div className="text-xs font-bold text-slate-700 mb-1">M07 — Tỷ lệ Tiến sĩ ({getVal('M07', currentYear) !== null ? `${getVal('M07', currentYear)}%` : 'Không có dữ liệu'})</div>
                  <div className="h-28 w-48 mx-auto relative">
                    <canvas ref={gaugeRef} />
                    <div className="absolute inset-x-0 bottom-2 text-center text-sm font-extrabold text-emerald-600">{getVal('M07', currentYear) !== null ? `${getVal('M07', currentYear)}%` : 'N/A'}</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        ) : (
          <div className="space-y-5">
            <section className="glass-card rounded-2xl p-4 flex flex-wrap items-center justify-between gap-4">
              <div className="flex flex-wrap items-center gap-4">
                <div className="flex items-center gap-2">
                  <label className="text-xs font-bold text-slate-600">📅 Năm học / Khóa:</label>
                  <select value={filterYear} onChange={(e) => setFilterYear(e.target.value)} className="bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold">
                    <option value="ALL">Tất cả năm học / khóa</option>
                    {uniqueYears.map((y) => <option key={y} value={y}>{y}</option>)}
                  </select>
                </div>
                <div className="flex items-center gap-2">
                  <label className="text-xs font-bold text-slate-600"> Ngành phân tích:</label>
                  <select value={filterDim} onChange={(e) => setFilterDim(e.target.value)} className="bg-white border border-slate-200 rounded-xl px-3 py-1.5 text-xs font-semibold">
                    <option value="ALL">Tất cả ngành phân tích</option>
                    {uniqueDims.map((d) => <option key={d} value={d}>{d}</option>)}
                  </select>
                </div>
              </div>
              <div className="text-xs font-semibold text-slate-500">Đang hiển thị: <span className="text-blue-600 font-extrabold">{filteredTable.length}</span> dòng</div>
            </section>

            <section className="glass-card rounded-2xl p-5">
              <div className="overflow-x-auto rounded-xl border border-slate-100">
                <table className="w-full text-xs text-left border-collapse">
                  <thead className="bg-slate-50 text-slate-500">
                    <tr>
                      <th className="py-3 px-4 font-semibold">Mã</th>
                      <th className="py-3 px-4 font-semibold">Năm học / Khóa</th>
                      <th className="py-3 px-4 font-semibold">Chiều phân tích</th>
                      <th className="py-3 px-4 font-semibold text-right">Giá trị</th>
                      <th className="py-3 px-4 font-semibold text-center">Tra cứu công thức (NFR-04)</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-100">
                    {filteredTable.map((r, i) => (
                      <tr key={i} className="hover:bg-blue-50/40 transition">
                        <td className="py-2.5 px-4 font-bold text-slate-700">{r.ma_chi_so}</td>
                        <td className="py-2.5 px-4 text-slate-500">{r.nam_hoc_hoac_khoa || r.nam_hoc || r.ky}</td>
                        <td className="py-2.5 px-4 text-slate-700">{r.chieu}</td>
                        <td className="py-2.5 px-4 text-right font-mono font-bold text-blue-600">{r.gia_tri} {DEFS[r.ma_chi_so.split('-')[0]]?.don_vi || ''}</td>
                        <td className="py-2.5 px-4 text-center">
                          <button onClick={() => setModalId(r.ma_chi_so.split('-')[0])} className="px-3 py-1 rounded-lg bg-blue-50 hover:bg-blue-100 text-blue-700 font-semibold transition">
                            🔍 Xem công thức
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </div>
        )}
      </main>

      {modalDef && (
        <div className="fixed inset-0 bg-slate-900/50 backdrop-blur-sm z-50 flex items-center justify-center p-4" onClick={() => setModalId(null)}>
          <div className="bg-white rounded-2xl max-w-2xl w-full p-6 shadow-2xl border border-slate-100" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-base font-extrabold text-slate-800">{modalId} — {modalDef.ten}</h3>
              <button onClick={() => setModalId(null)} className="w-8 h-8 rounded-full bg-slate-100 hover:bg-slate-200 font-bold text-slate-600">✕</button>
            </div>
            <div className="text-xs font-bold text-amber-800 mb-1.5">📐 Công thức toán học (NFR-04)</div>
            <div className="bg-amber-50 border border-amber-200 rounded-xl p-3 font-mono text-xs text-amber-950 mb-3">{modalDef.cong_thuc}</div>
            <div className="text-xs text-slate-500">🗂 Nguồn: <code className="bg-slate-100 px-1.5 py-0.5 rounded">{modalDef.nguon}</code> &nbsp;|&nbsp; 📏 Đơn vị: <strong>{modalDef.don_vi}</strong></div>
          </div>
        </div>
      )}
    </div>
  )
}
