import React, {useState} from 'react'

const Header = () => {
  const [MenuIsOpen, setMenuIsOpen] = useState(false);

  return (
    <header className='mb-5'>
      {/* Desktop Navigation */}
      <div className='mt-3'>
        <a href="/" className='justify-center'> Home </a>
        <a href="/blog" className='justify-center'> Blog </a>
        <a href="/parks" className='justify-center'> Parks </a>
        <a href="/libraries" className='justify-center'> Libraries </a>
      </div>
      
      {/* Mobile-optimized Navigation */}
    </header>
  )
}

export default Header