import { useEffect, useRef, useState } from "react"
import PageNavigation from "../PageNavigation/PageNavigation"
import "./PageViewer.css"

export default function PageViewer({ page, currentPage, availablePages, totalPages, loading, onPrevious, onNext }) {
  const [displayedPage, setDisplayedPage] = useState(page)
  const [turning, setTurning] = useState(false)
  const [direction, setDirection] = useState(null)
  const previousPage = useRef(currentPage)
  useEffect(() => {
    if (!page) return
    if (displayedPage && previousPage.current !== currentPage) {
      setDirection(currentPage > previousPage.current ? "next" : "previous")
      setTurning(true)
      const timer = setTimeout(() => { setDisplayedPage(page); setTurning(false); setDirection(null) }, 560)
      previousPage.current = currentPage
      return () => clearTimeout(timer)
    }
    setDisplayedPage(page)
    previousPage.current = currentPage
  }, [page, currentPage])
  return <div className="page-viewer"><div className="book-container">
    {loading && !displayedPage ? <div className="page-loading">Loading page...</div> : <>
      <div className="book-page page-underneath"><div className="page-inner"><div className="page-text">{page?.text}</div></div></div>
      {displayedPage && turning && <div className={`book-page page-peeling ${direction}`}><div className="page-inner"><div className="page-text">{displayedPage.text}</div></div></div>}
      {!turning && <div className="book-page page-current"><div className="page-inner"><div className="page-text">{displayedPage?.text}</div></div></div>}
    </>}
  </div><PageNavigation currentPage={currentPage} availablePages={availablePages} totalPages={totalPages} onPrevious={onPrevious} onNext={onNext} disabled={loading || turning} /></div>
}
