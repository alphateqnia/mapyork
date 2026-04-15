import React, {useState} from 'react'
import {Link} from 'react-router-dom'

const Header = () => {
  const [MenuIsOpen, setMenuIsOpen] = useState(false);

  return (
    <header className='mb-5'>
      {/* Desktop Navigation */}
      <div className='flex justify-between rounded bg-gray-300 from-yellow-200 to-blue-500 p-5'>
        <div className='text-green-900'>
          <Link to={'/'} className=''>MapYork</Link>
        </div>
        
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
        <div className='flex flex-col sm:hidden justify-around bg-gray-300'>
          <Link to={'/'}>Home</Link>
          <a href="/blog" className='justify-center'> Blog </a>
        </div>
      )}
    </header>
  )
}

export default Header