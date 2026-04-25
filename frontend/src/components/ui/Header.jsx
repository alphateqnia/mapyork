import React, {useState} from 'react'
import {Link} from 'react-router-dom'

const Header = () => {
  const [MenuIsOpen, setMenuIsOpen] = useState(false);

  return (
    <header className='flex justify-between mb-5'>
      {/* Desktop Navigation */}
      <div className='flex justify-between rounded bg-gray-300 from-yellow-200 to-blue-500 p-6 min-w-screen'>
        <h3 className=''>
          <Link to={'/'} className='text-green-900 font-extrabold'>MapYork</Link>
        </h3>
        
        <div className='hidden sm:flex gap-3'>
          <a href="/blog" className=''> Blog </a>
          <a href="/parks" className=''> Parks </a>
          <a href="/libraries" className=''> Libraries </a>
        </div>
        <span 
          className='sm:hidden font-bold cursor-pointer text-blue-500'
          onClick={() => setMenuIsOpen(!MenuIsOpen)}
        >☰</span>
      </div>
      
      
      {/* Mobile-optimized Navigation */}
      {MenuIsOpen && (
        <div className={`absolute sm:hidden left-0 top-24x bg-gray-300 rounded ml-4
          w-[500px] flex flex-col items-center pt-2 gap-1 
          font-semibold text-lg transform transition-transform
          hover:bg-gray-400
        ${MenuIsOpen ? 'block': 'hidden'}`}
        style={{transsition: 'transition 0.3s ease, opacity 0.3s ease'}}
        onClick={() => setMenuIsOpen(!MenuIsOpen)}>
          <Link to={'/'} className=''>Home</Link>
          <a href="/blog" className='justify-center'> Blog </a>
        </div>
      )}
    </header>
  )
}

export default Header