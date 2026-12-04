import "./PageNavigation.css"


function PageNavigation({
  currentPage,
  availablePages,
  totalPages,
  onPrevious,
  onNext,
  disabled,
}) {
  return (
    <div className="page-navigation">

      <button
        onClick={onPrevious}
        disabled={
          disabled ||
          currentPage <= 1
        }
      >
        ←
      </button>

      <span>
        Page {currentPage} / {totalPages}
      </span>

      <button
        onClick={onNext}
        disabled={
          disabled ||
          currentPage >= availablePages
        }
      >
        →
      </button>

    </div>
  )
}

export default PageNavigation